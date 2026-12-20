# Starter · Nexo Concilia (API micro-SaaS)

Plantilla para pasar de **demo** (demo4, Streamlit + pandas, un solo usuario) a **producto** (API multi-empresa que se cobra por suscripción). Es el patrón a copiar para los demás micro-SaaS.

```
starter-nexo-concilia/
├── app/
│   ├── engine.py     ← lógica de negocio pura (sin FastAPI, sin pandas) → fácil de probar
│   └── main.py       ← API: API key por empresa, límites de tamaño, conteo de uso
├── tests/test_engine.py
├── sample_data/      ← banco.csv (coma) y libro.csv (punto y coma, formato ecuatoriano)
├── Dockerfile        ← usuario no-root, listo para Railway / Render / VPS
└── .env.example
```

## Qué mejora frente al demo4

| Demo4 | Starter |
|---|---|
| Solo monto + fecha (±3 días), el primero que encuentra | 1º referencia exacta, 2º monto + fecha **el más cercano** |
| No detecta montos distintos con misma referencia | Lista `diferencias_monto` con la diferencia exacta |
| `float` (errores de centavos) | `Decimal` a 2 decimales |
| Solo formato `1234.56` | Acepta `1.234,56`, `1234,56`, `$2500`, fechas `DD/MM/AAAA` |
| Datos generados con Faker | Archivos reales subidos por el cliente |
| Un usuario | Multi-empresa con API key + conteo de uso para facturar |

## Correr

```bash
python -m unittest discover -s tests          # 6 pruebas, solo librería estándar
pip install -r requirements.txt
set NEXO_API_KEYS=demo:clave-demo-123          # Linux/Mac: export ...
uvicorn app.main:app --reload --port 8600
```

Probar (o abrir http://localhost:8600/docs):

```bash
curl -H "X-API-Key: clave-demo-123" -F banco=@sample_data/banco.csv -F libro=@sample_data/libro.csv http://localhost:8600/v1/conciliaciones
```

Con los datos de ejemplo: 10 movimientos, **7 conciliados (70%)**, 1 diferencia de monto (REF-1008: 980 vs 890), 2 solo en banco (comisión e IVA bancario), 2 solo en libro (cheque y depósito en tránsito).

## Siguientes pasos (en orden)

1. **Base de datos**: Postgres con tablas `tenants`, `api_keys` (hash SHA-256), `conciliaciones` (resultado JSON + `tenant_id`). Reemplazar `TENANTS` y `USO` en `main.py`.
2. **Front**: reusar la UI de demo4 (Streamlit) llamando a esta API, o un panel Next.js con el mismo estilo de la landing.
3. **Reglas por empresa**: tolerancia, palabras clave de comisiones ("COMISION", "IVA SERV") para auto-clasificarlas.
4. **Formatos de banco**: un parser por banco (cada extracto tiene columnas distintas) → `parsers/banco_x.py`.
5. **Exportar Excel** (reusar `exportar_excel` de demo4) y **bitácora** de quién ejecutó qué.
6. **Cobro**: plan mensual con N conciliaciones; `/v1/uso` ya entrega el conteo.

Ver la guía completa: [`../GUIA_MICROSAAS.md`](../GUIA_MICROSAAS.md).
