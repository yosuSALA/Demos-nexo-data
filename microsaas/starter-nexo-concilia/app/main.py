"""
Nexo Concilia — API micro-SaaS multi-empresa (FastAPI).

Ejecutar:
    pip install -r requirements.txt
    set NEXO_API_KEYS=demo:clave-demo-123        (Windows)  |  export NEXO_API_KEYS=... (Linux)
    uvicorn app.main:app --reload --port 8600

Probar:
    curl -H "X-API-Key: clave-demo-123" \
         -F banco=@sample_data/banco.csv -F libro=@sample_data/libro.csv \
         http://localhost:8600/v1/conciliaciones
Docs interactivas: http://localhost:8600/docs
"""

from __future__ import annotations

import hmac
import os
import time
import uuid

from fastapi import Depends, FastAPI, File, Header, HTTPException, Query, UploadFile

from .engine import ErrorFormato, conciliar, leer_csv

MAX_BYTES = 5 * 1024 * 1024  # 5 MB por archivo


def _cargar_tenants() -> dict[str, str]:
    """NEXO_API_KEYS='empresa1:clave1,empresa2:clave2' -> {clave: empresa}.
    En producción: tabla 'tenants' en Postgres con la clave guardada como hash."""
    raw = os.getenv("NEXO_API_KEYS", "")
    out = {}
    for par in filter(None, (p.strip() for p in raw.split(","))):
        tenant, _, key = par.partition(":")
        if tenant and key:
            out[key] = tenant
    return out


TENANTS = _cargar_tenants()
USO: dict[str, int] = {}  # conteo de uso por empresa (para facturación). En producción: Postgres.

app = FastAPI(title="Nexo Concilia API", version="0.1.0",
              description="Conciliación bancaria automática como servicio — Nexo Data")


def tenant_actual(x_api_key: str = Header(..., alias="X-API-Key")) -> str:
    for key, tenant in TENANTS.items():
        if hmac.compare_digest(key, x_api_key):
            return tenant
    raise HTTPException(status_code=401, detail="API key inválida")


async def _leer(f: UploadFile, tipo: str):
    data = await f.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise HTTPException(413, f"Archivo de {tipo} supera 5 MB")
    try:
        return leer_csv(data, tipo)
    except (ErrorFormato, UnicodeDecodeError) as e:
        raise HTTPException(422, str(e)) from None


@app.get("/health")
def health():
    return {"ok": True, "servicio": "nexo-concilia", "tenants": len(TENANTS)}


@app.post("/v1/conciliaciones")
async def crear_conciliacion(
    banco: UploadFile = File(..., description="Extracto bancario CSV"),
    libro: UploadFile = File(..., description="Libro mayor / auxiliar de bancos CSV"),
    tolerancia_dias: int = Query(3, ge=0, le=15),
    tenant: str = Depends(tenant_actual),
):
    t0 = time.perf_counter()
    resultado = conciliar(await _leer(banco, "banco"), await _leer(libro, "libro"), tolerancia_dias)
    USO[tenant] = USO.get(tenant, 0) + 1
    return {
        "id": str(uuid.uuid4()),
        "empresa": tenant,
        "ms": round((time.perf_counter() - t0) * 1000, 1),
        **resultado.to_dict(),
    }


@app.get("/v1/uso")
def uso(tenant: str = Depends(tenant_actual)):
    return {"empresa": tenant, "conciliaciones": USO.get(tenant, 0)}
