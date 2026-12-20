# Guía: de demo a micro-SaaS

Guía práctica para convertir los demos de Nexo Data en productos que se cobran por suscripción. Está pensada para que el equipo la complete con su propia experiencia: cada sección termina con decisiones pendientes (☐).

---

## 1. Qué es (y qué no es) un micro-SaaS para nosotros

- **Un problema, una herramienta.** "Concilio sus bancos cada mañana", no "ERP completo".
- **Se activa en días, no meses.** El cliente sube archivos o conecta su sistema y ya ve valor.
- **Mismo código para todas las empresas** (multi-tenant). Lo que cambia por cliente va en configuración, nunca en un fork del código.
- **Ingresos recurrentes.** Suscripción mensual + implementación inicial opcional.
- Si el cliente necesita algo único → eso es **proyecto a medida** (opción 2 de la landing), y puede terminar alimentando un producto.

---

## 2. Arquitectura base (igual para todos los productos)

```
        Cliente (navegador / Excel / ERP)
                  │  HTTPS
        ┌─────────▼──────────┐
        │  Front (Next.js)   │  panel, login, carga de archivos, dashboards
        └─────────┬──────────┘
                  │  REST + JWT / API key
        ┌─────────▼──────────┐       ┌──────────────┐
        │  API (FastAPI)     │──────►│ Postgres     │  tenants, usuarios, resultados, bitácora
        │  app/engine.py     │       └──────────────┘
        └─────────┬──────────┘       ┌──────────────┐
                  ├─────────────────►│ Cola + worker│  procesos largos, tareas programadas
                  │                  └──────────────┘
                  └─────────────────► IA (LLM), correo, SFTP, APIs de bancos/SRI
```

Reglas:

1. **Lógica pura separada** (`engine.py`): sin web, sin base de datos → se prueba con `unittest` en milisegundos. Ver `starter-nexo-concilia/`.
2. **Cada fila de la base lleva `tenant_id`**. Toda consulta filtra por él (o usar Row Level Security de Postgres).
3. **Streamlit sirve para demos y pilotos**; para producto, panel Next.js con el estilo de la landing.
4. **Un repo por producto** al principio; cuando haya 3+ productos en producción, extraer lo común (login, tenants, cobro) a un "Portal Nexo".

Stack recomendado (lo que el equipo ya domina): Python/FastAPI o C#/.NET para la API, Postgres, Next.js, Docker.

☐ Decidir: ¿API en Python (reusa demos) o C# (.NET 8, experiencia bancaria)? Se pueden mezclar por producto.

---

## 3. Seguridad mínima antes de cobrar a un cliente

| Área | Mínimo |
|---|---|
| Acceso | Login con contraseña fuerte + 2FA para administradores; API keys guardadas como hash |
| Aislamiento | `tenant_id` en todas las tablas + pruebas que verifiquen que A no ve datos de B |
| Datos en tránsito | Solo HTTPS; SFTP/PGP para archivos bancarios |
| Datos en reposo | Disco cifrado del proveedor; columnas sensibles (cuentas, cédulas) cifradas |
| Secretos | Variables de entorno / gestor de secretos. Nunca en el repo |
| Bitácora | Quién hizo qué y cuándo, sin borrar |
| Respaldos | Diarios, probados (restaurar al menos una vez al mes) |
| Ley | **LOPDP Ecuador**: aviso de privacidad, contrato de encargado del tratamiento, borrar datos al terminar el contrato |
| IA | No enviar datos personales al LLM si no es necesario; anonimizar; indicar al cliente qué proveedor de IA se usa |

---

## 4. Cobro y precios

**Modelo sugerido** (validar con 5–10 clientes antes de fijarlo):

| Plan | Para | Incluye |
|---|---|---|
| Inicial | Pyme, 1 empresa | 1 producto, uso limitado, soporte por correo |
| Profesional | Empresa mediana / estudio contable | Más volumen, varias empresas o RUCs, soporte prioritario |
| A medida | Integración con ERP/banco | Implementación + mensualidad |

- Cobrar **implementación** aparte cuando haya integración (conexión al ERP, SFTP con el banco).
- Facturación electrónica propia del SRI por cada cobro.
- Pasarelas locales para cobro recurrente con tarjeta (evaluar Payphone, Kushki u otras); transferencia bancaria para empresas.
- Medir uso desde el día 1 (`/v1/uso` en el starter) para saber qué plan necesita cada cliente.

☐ Definir precios reales por plan después de los primeros pilotos.

---

## 5. Despliegue

| Etapa | Dónde | Nota |
|---|---|---|
| Demo | Servidor actual con Tailscale | Solo red privada, perfecto para reuniones |
| Piloto (1–3 clientes) | Railway / Render / VPS con Docker | Dominio `app.nexodata.ec`, HTTPS automático |
| Producción | VPS o nube con Postgres gestionado | Respaldos automáticos, monitoreo, alertas |

Checklist de salida a producción:

- [ ] `docker build` sin secretos dentro de la imagen
- [ ] Variables de entorno configuradas en el proveedor
- [ ] Postgres con respaldo automático
- [ ] Monitoreo de caídas (UptimeRobot o similar) y logs centralizados
- [ ] Pruebas automáticas en cada push (GitHub Actions: `python -m unittest`)
- [ ] Términos de servicio + aviso de privacidad (LOPDP)

---

## 6. Ruta por producto

Orden recomendado: **Concilia → Cobra → Alertas → Cotiza → Asistente → SRI → Precios → Insights → Talento** (de menor a mayor esfuerzo para el valor que dan).

### Nexo Concilia (demo4 → `starter-nexo-concilia/`)
- ✅ Motor con referencia + monto/fecha, `Decimal`, formatos ecuatorianos, API multi-empresa.
- ☐ Parsers por banco (cada extracto tiene columnas distintas).
- ☐ Auto-clasificar comisiones e IVA bancario con reglas por empresa.
- ☐ Descarga SFTP automática del extracto (experiencia de Josué con core bancario).
- ☐ Exportar Excel (reusar `exportar_excel` de demo4) + panel web.

### Nexo Cobra (demo12 + demo7)
- ☐ Unir el aging de demo12 con el envío masivo de demo7 en un flujo: *aging → segmentar por mora → enviar estado de cuenta*.
- ☐ Plantillas de recordatorio por tramo (1–30, 31–60, 61–90, +90 días).
- ☐ Registro de promesas de pago y enlace de pago en el correo.
- ☐ Conectar a cuentas por cobrar del ERP del cliente (empezar por Excel/CSV).

### Nexo Alertas (demo8)
- ☐ Multi-empresa y carga de contratos por Excel.
- ☐ Alertas por WhatsApp además de correo.
- ☐ Extraer fechas de vencimiento desde PDFs con IA.

### Nexo Cotiza (demo10)
- ☐ Catálogo de productos y precios por empresa.
- ☐ Plantilla PDF con logo del cliente (reusar motor de demo3).
- ☐ Historial y conversión cotización → pedido.

### Nexo Asistente (demo15)
- ☐ Carga de documentos por empresa con índice separado por `tenant_id`.
- ☐ Citas de la fuente en cada respuesta (ya es la base del RAG).
- ☐ Permisos: que cada área solo consulte sus documentos.

### Nexo SRI (demo6 + demo1)
- ☐ Validar reglas del ATS con un contador antes de venderlo.
- ☐ Leer comprobantes electrónicos (XML) recibidos para armar el anexo automáticamente.
- ☐ Reporte de diferencias facturas vs. retenciones.

### Nexo Precios (demo13)
- ☐ Respetar términos de uso de cada sitio; priorizar fuentes públicas y feeds oficiales.
- ☐ Histórico de precios y alertas por umbral.

### Nexo Insights (Demo11)
- ☐ Pasar de app de escritorio a panel web con los datos procesados.
- ☐ Comparativo "su empresa vs. su sector" (ratios financieros).

### Nexo Talento (demo9 + demo14)
- ☐ Completar nómina con reglas del Código del Trabajo (décimos, fondos de reserva, IESS) validadas por un especialista.
- ☐ Unificar login de asistencia y evaluación 360°.

---

## 7. Plantilla para un producto nuevo

1. Copiar `starter-nexo-concilia/` → `starter-nexo-<producto>/`.
2. Reemplazar `app/engine.py` con la lógica del demo (sin Streamlit, sin `print`).
3. Escribir pruebas con un caso feliz, un caso con error de formato y un caso borde.
4. Exponer 1–2 endpoints en `app/main.py`; reutilizar `tenant_actual`.
5. Agregar el producto a `README.md`, al `showcase/index.html` y a `MicroSaasSection.jsx` de la landing.

---

## 8. Pendientes del negocio (no técnicos)

- ☐ Confirmar autorización para mencionar Banco Guayaquil en la landing.
- ☐ Nombre y rol del ingeniero de software del equipo.
- ☐ Confirmar con qué ERPs/CRMs ya se integró realmente (Odoo, Contífico, SAP B1, Zoho, HubSpot).
- ☐ Registrar dominio `nexodata.ec` y el correo `contacto@nexodata.ec`.
- ☐ Primeros 3 pilotos: ¿qué empresas y qué producto?
