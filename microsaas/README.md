# Nexo Data · Catálogo Micro-SaaS

Cada producto nace de un demo que ya funciona en esta carpeta. La landing (sección **Productos**, `#productos`) muestra exactamente este catálogo.

| Producto | Demo base | Para quién | Estado real | Puerto demo |
|---|---|---|---|---|
| **Nexo Concilia** – conciliación bancaria | `demo4` + `starter-nexo-concilia/` | Contabilidad, tesorería | ✅ Demo + starter API | 8504 |
| **Nexo Cobra** – cartera y cobranza | `demo12` (aging) + `demo7` (envío masivo) | Crédito y cobranza | ✅ Demos separados, unir | 8502 |
| **Nexo SRI** – ATS y cruces tributarios | `demo6` (ATS XML) + `demo1` (bot SRI) | Contadores, estudios contables | 🟡 Validar con contador real | — |
| **Nexo Alertas** – vencimientos | `demo8` | Legal, administración | ✅ | 8508 |
| **Nexo Cotiza** – cotizaciones con IA | `demo10` | Ventas | ✅ | 8505 |
| **Nexo Precios** – competencia | `demo13` | Retail, distribuidoras | ✅ | 8503 |
| **Nexo Asistente** – chatbot RAG | `demo15` | Toda la empresa | ✅ | 8506 |
| **Nexo Insights** – Supercias | `Demo11` | Gerencia, banca, analistas | ✅ (app de escritorio) | — |
| **Nexo Talento** – RRHH + 360° | `demo9` + `demo14` | Recursos humanos | 🟡 Nómina por completar | 3000 / 3001 |
| *(complemento)* Reportes PDF | `demo3` | Todos los productos | 🟡 Pulido final | — |
| *(complemento)* Ventas en tiempo real | `demo5` + Power BI | Gerencia comercial | ✅ | — |

Servidor de demos: Tailscale `100.101.185.36` (ver `../README.md`).

## Contenido de esta carpeta

| Ruta | Qué es |
|---|---|
| `showcase/index.html` | Página para presentar el catálogo en reuniones (abrir en el navegador, funciona sin internet salvo fuentes). |
| `GUIA_MICROSAAS.md` | Cómo llevar cada demo a producto: arquitectura, seguridad, cobro, despliegue y ruta por producto. |
| `starter-nexo-concilia/` | Plantilla funcional (API multi-empresa + pruebas + Docker). Copiarla para los otros productos. |
| `brand/` | Nexi (retrato y logo) en SVG, misma arte que la landing. |

## Cómo presentar en una reunión (15 min)

1. Abrir `showcase/index.html` → explicar las 2 opciones (micro-SaaS vs. a medida).
2. Elegir **un** producto según el dolor del cliente (cobranza y conciliación son los que más venden).
3. Mostrar el demo en vivo con el link de Tailscale.
4. Cerrar con piloto de 30 días con datos reales del cliente (anonimizados si lo pide).
