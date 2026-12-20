# NEXO DATA CONSULTING - Catálogo de Demos

> 🚀 **Nuevo:** catálogo de productos micro-SaaS, guía para llevar cada demo a producto y starter API → [`microsaas/`](microsaas/README.md)

Catálogo de demos técnicas y productos automatizados de Nexo Data Consulting para el mercado de Guayaquil, Ecuador (2026).

> **📅 Última actualización:** 15 de Mayo de 2026 — Auditoría completa Hermes AI
>
> **Nota:** Todos los avances y la consolidación técnica del catálogo realizados este día fueron iniciados y liderados por **Josue** con el apoyo de **Antigravity**.

## 🌐 Demos en Vivo (Acceso Tailscale)
> Conéctate a la red Tailscale de Nexo Data para acceder a las apps en tiempo real.
> IP del servidor: `100.108.226.8`
>
> **📅 Estado:** 15 de Mayo de 2026 — Auditoría Hermes AI

| # | Demo | Enlace | Estado |
|---|------|--------|--------|
| 2 | Dashboard Ejecutivo Financiero | [http://100.108.226.8:8510](http://100.108.226.8:8510) | ✅ Online |
| 4 | Bot de conciliación bancaria | [http://100.108.226.8:8504](http://100.108.226.8:8504) | ✅ Online |
| 5 | Dashboard de ventas en tiempo real | [http://100.108.226.8:8511](http://100.108.226.8:8511) | ✅ Online |
| 7 | Envío masivo de reportes (RRHH) | [http://100.108.226.8:8513](http://100.108.226.8:8513) | 🟡 Backend OK |
| 8 | Monitor de vencimiento de contratos | [http://100.108.226.8:8508](http://100.108.226.8:8508) | ✅ Online |
| 9 | Portal de asistencia de empleados (RRHH) | [http://100.108.226.8:3002](http://100.108.226.8:3002) | ✅ Online |
| 10 | Cotizador inteligente con IA | [http://100.108.226.8:8505](http://100.108.226.8:8505) | ✅ Online |
| 12 | Dashboard de cartera vencida | [http://100.108.226.8:8502](http://100.108.226.8:8502) | ✅ Online |
| 13 | Scraper de precios de competencia | [http://100.108.226.8:8503](http://100.108.226.8:8503) | ✅ Online |
| 14 | App de evaluación de desempeño 360° | [http://100.108.226.8:3001](http://100.108.226.8:3001) | 🔴 Código demo9 |
| 15 | Chatbot de consultas internas con IA | [http://100.108.226.8:8506](http://100.108.226.8:8506) | ✅ Online |
| 18 | Asistente Legal Laboral (Ecuador) | [http://100.108.226.8:8512](http://100.108.226.8:8512) | ✅ Online |

---

## 🚀 Estado del Portafolio de Demos

| # | Demo / Producto | Estado | Responsable |
|---|-----------------|--------|-------------|
| 1 | Bot descarga y cruce SRI + Analytics | ✅ Mejorado | Chacha / Josue |
| 2 | Dashboard financiero ejecutivo | ✅ Hecho | Matthew / Josue |
| 3 | Reporte PDF automático mensual | 📁 Archivado | Josue |
| 4 | Bot de conciliación bancaria | ✅ Hecho | Chacha / Josue |
| 5 | Dashboard de ventas en tiempo real | ✅ Hecho | Matthew / Chacha |
| 6 | Generador automático de ATS (SRI) | ✅ Hecho | Josue |
| 7 | Bot envío masivo de reportes por email | ✅ Hecho | Danilo / Josue |
| 8 | Monitor de vencimiento de contratos | ✅ Hecho | Matthew / Josue |
| 9 | Portal de asistencia de empleados (RRHH) | ✅ Hecho | Andrés / Josue |
| 10 | Cotizador inteligente con IA | ✅ Hecho | Josue |
| 11 | ETL automático SUPERCIAS + dashboard | ✅ Hecho | Josue / Mathew |
| 12 | Dashboard de cartera vencida | ✅ Hecho | Matthew / Josue |
| 13 | Scraper de precios de competencia | ✅ Hecho | Chacha / Josue |
| 14 | App de evaluación de desempeño 360° | 🟡 En Desarrollo | Andrés |
| 15 | Chatbot de consultas internas con IA | ✅ Hecho | Josue |
| 18 | Asistente Legal Laboral (Ecuador) | ✅ Hecho | Josue |

## 📁 Estructura del Repositorio

- `demo1/`: Bot SRI + Analítica de Ventas.
- `demo2/`: Dashboard Ejecutivo Financiero.
- `demo18/`: Asistente Legal Laboral (Liquidaciones).
- `demo3_archived/`: (Obsoleto) Generador de PDFs.


## 📋 Asignación de Tareas y Pendientes (Roadmap 2026)

Este listado detalla las responsabilidades inmediatas. **Meta Semana 3:** Eliminar todos los estados en "Rojo". Se debe aplicar la estética **Premium / Dark Mode** en todas las interfaces web.

### 🎯 Josue (Líder / Danilo)
- **[URGENTE] Nexo Hub:** Liderar la implementación de la Landing Page principal.
- **Demo #3 (Reportes PDF):** Estandarizar el motor de plantillas HTML y asegurar que el generador sea multi-empresa.
- **Revisión General:** Auditoría estética de todas las demos antes de presentarlas a clientes C-Level.

### 📊 Mathew (Atraso Crítico - Prioridad Máxima)
- **Demo #2 (Dashboard Ejecutivo):** Crear estructura base en `demo2/app.py`. Debe incluir P&L, Burn Rate y EBITDA (Look Premium).
- **Demo #5 (Ventas):** Finalizar la UI en Streamlit. Los datos ya existen, falta la visualización de alto impacto.
- **Tarea de Revisión:** Auditar la **Demo #12** y actualizar su CSS para que coincida con el nuevo diseño Dark Mode de la Demo 8.

### 🛠️ [CHACHA]
- **Demo #13 (Scraper):** Corregir errores de lógica en la extracción y mejorar el contraste de la tabla comparativa.
- **Demo #1 (Bot SRI):** Modularizar el código para permitir descargas masivas por rango de fechas (con manejo automático de errores).
- **Tarea de Revisión:** Testear la **Demo #6** (SRI/ATS) con datos reales y verificar que el XML generado sea válido en el validador del SRI.

### 👤 Andrés
- **Demo #14 (Evaluación 360°):** Finalizar el módulo de "Resultados Individuales" y la vista de "Radar Chart" para las competencias.
- **Demo #9 (Portal RRHH):** Optimizar la carga del mapa de geolocalización y corregir el responsivo en móviles.
- **Tarea de Revisión:** Revisar todos los `README.md` de las demos técnicas (1, 4, 6, 13) y simplificar el lenguaje para que sea entendible por un gerente no-técnico.

### 🐳 Nexo Team (Infraestructura)
- **Dockerización:** Cada miembro debe crear su `Dockerfile` siguiendo el estándar del equipo.
- **Tailscale:** Asegurar la disponibilidad 24/7 del servidor `100.108.226.8`.

---
**Nexo Data Consulting**
*Conectamos tus datos con decisiones inteligentes.*
Guayaquil, Ecuador · 2026



