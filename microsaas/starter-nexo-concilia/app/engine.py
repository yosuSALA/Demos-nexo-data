"""
Nexo Concilia — motor de conciliación bancaria (sin dependencias externas).

Evolución del demo4 (pandas + iterrows) a un motor puro de Python que:
  1. Cruza primero por referencia exacta (si el monto coincide).
  2. Luego por monto exacto dentro de una ventana de ±N días (el más cercano gana).
  3. Marca como "diferencia de monto" las referencias iguales con montos distintos.
  4. Devuelve un resumen listo para API / dashboard.

Formato CSV esperado (encabezados, separador coma o punto y coma):
  banco.csv: fecha, descripcion, referencia, monto      (monto + ingreso / - egreso)
  libro.csv: fecha, comprobante, concepto, referencia, monto
Fechas en YYYY-MM-DD o DD/MM/YYYY. Montos con punto o coma decimal.
"""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass, field, asdict
from datetime import date, datetime
from decimal import Decimal, InvalidOperation


@dataclass
class Movimiento:
    fila: int
    fecha: date
    referencia: str
    monto: Decimal
    detalle: str
    extra: dict = field(default_factory=dict)


@dataclass
class Resultado:
    conciliados: list[dict]
    diferencias_monto: list[dict]
    solo_banco: list[dict]
    solo_libro: list[dict]
    resumen: dict

    def to_dict(self) -> dict:
        return asdict(self)


class ErrorFormato(ValueError):
    """CSV con columnas o valores inválidos."""


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------

def _fecha(valor: str, fila: int) -> date:
    v = valor.strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(v, fmt).date()
        except ValueError:
            continue
    raise ErrorFormato(f"Fila {fila}: fecha inválida '{valor}'")


def _monto(valor: str, fila: int) -> Decimal:
    v = valor.strip().replace("$", "").replace(" ", "")
    if "," in v and "." in v:          # 1.234,56 -> 1234.56
        v = v.replace(".", "").replace(",", ".") if v.rfind(",") > v.rfind(".") else v.replace(",", "")
    elif "," in v:                     # 1234,56 -> 1234.56
        v = v.replace(",", ".")
    try:
        return Decimal(v).quantize(Decimal("0.01"))
    except InvalidOperation:
        raise ErrorFormato(f"Fila {fila}: monto inválido '{valor}'") from None


def leer_csv(contenido: str | bytes, tipo: str) -> list[Movimiento]:
    """tipo = 'banco' | 'libro'."""
    if isinstance(contenido, bytes):
        contenido = contenido.decode("utf-8-sig")
    muestra = contenido[:2048]
    delim = ";" if muestra.count(";") > muestra.count(",") else ","
    lector = csv.DictReader(io.StringIO(contenido), delimiter=delim)
    if not lector.fieldnames:
        raise ErrorFormato(f"Archivo de {tipo} vacío")
    campos = {c.strip().lower() for c in lector.fieldnames}
    requeridos = {"fecha", "referencia", "monto"}
    faltan = requeridos - campos
    if faltan:
        raise ErrorFormato(f"Archivo de {tipo}: faltan columnas {sorted(faltan)}")

    movs = []
    for i, raw in enumerate(lector, start=2):
        row = {k.strip().lower(): (v or "").strip() for k, v in raw.items() if k}
        if not any(row.values()):
            continue
        detalle = row.get("descripcion") or row.get("concepto") or ""
        extra = {k: v for k, v in row.items() if k not in {"fecha", "referencia", "monto", "descripcion", "concepto"}}
        movs.append(Movimiento(i, _fecha(row["fecha"], i), row["referencia"], _monto(row["monto"], i), detalle, extra))
    return movs


# ---------------------------------------------------------------------------
# Motor
# ---------------------------------------------------------------------------

def _fmt(m: Movimiento) -> dict:
    return {"fila": m.fila, "fecha": m.fecha.isoformat(), "referencia": m.referencia,
            "monto": str(m.monto), "detalle": m.detalle, **m.extra}


def conciliar(banco: list[Movimiento], libro: list[Movimiento], tolerancia_dias: int = 3) -> Resultado:
    pendientes_libro = list(libro)
    conciliados, diferencias, solo_banco = [], [], []

    por_ref: dict[str, list[Movimiento]] = {}
    for m in pendientes_libro:
        if m.referencia:
            por_ref.setdefault(m.referencia, []).append(m)

    sin_match: list[Movimiento] = []
    # Paso 1: referencia exacta
    for b in banco:
        cands = por_ref.get(b.referencia) if b.referencia else None
        if cands:
            mismo = next((c for c in cands if c.monto == b.monto), None)
            if mismo:
                cands.remove(mismo)
                pendientes_libro.remove(mismo)
                conciliados.append({"regla": "referencia", "banco": _fmt(b), "libro": _fmt(mismo),
                                    "desfase_dias": abs((b.fecha - mismo.fecha).days)})
                continue
            c = cands.pop(0)
            pendientes_libro.remove(c)
            diferencias.append({"banco": _fmt(b), "libro": _fmt(c), "diferencia": str(b.monto - c.monto)})
            continue
        sin_match.append(b)

    # Paso 2: monto exacto + ventana de fechas (el más cercano gana)
    for b in sin_match:
        mejor, mejor_dias = None, None
        for c in pendientes_libro:
            if c.monto != b.monto:
                continue
            dias = abs((b.fecha - c.fecha).days)
            if dias <= tolerancia_dias and (mejor_dias is None or dias < mejor_dias):
                mejor, mejor_dias = c, dias
        if mejor:
            pendientes_libro.remove(mejor)
            conciliados.append({"regla": "monto+fecha", "banco": _fmt(b), "libro": _fmt(mejor), "desfase_dias": mejor_dias})
        else:
            solo_banco.append(_fmt(b))

    solo_libro = [_fmt(c) for c in pendientes_libro]
    total_b = len(banco) or 1
    resumen = {
        "movimientos_banco": len(banco),
        "movimientos_libro": len(libro),
        "conciliados": len(conciliados),
        "diferencias_monto": len(diferencias),
        "solo_banco": len(solo_banco),
        "solo_libro": len(solo_libro),
        "porcentaje_conciliado": round(100 * len(conciliados) / total_b, 1),
        "monto_solo_banco": str(sum((Decimal(x["monto"]) for x in solo_banco), Decimal("0.00"))),
        "monto_solo_libro": str(sum((Decimal(x["monto"]) for x in solo_libro), Decimal("0.00"))),
        "tolerancia_dias": tolerancia_dias,
    }
    return Resultado(conciliados, diferencias, solo_banco, solo_libro, resumen)
