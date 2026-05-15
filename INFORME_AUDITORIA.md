# INFORME DE AUDITORÍA — Nexo Data Demos
> Fecha: 2026-05-15 | Auditor: Hermes AI (Josue)

## Resumen Ejecutivo

Auditoría completa del portafolio 15 demos. 12 servicios web levantados, 2 CLI funcionales, 1 pendiente (frontend demo7).

---

## Estado Operativo (15/May 01:54 PM)

| # | Demo | Puerto | Stack | Estado |
|---|------|--------|-------|--------|
| 1 | Bot SRI | CLI | Python/Playwright | ✅ Funcional |
| 2 | Dashboard Ejecutivo | 8510 | Streamlit | ✅ Online |
| 4 | Conciliación Bancaria | 8504 | Streamlit | ✅ Online |
| 5 | Dashboard Ventas | 8511 | Streamlit | ✅ Online |
| 6 | ATS SRI | CLI | Python/XML | ✅ Funcional |
| 7 | Envío Masivo Reportes | 8513+5173 | FastAPI+React | 🟡 Backend OK, frontend sin node_modules |
| 8 | Monitor Contratos | 8508 | Streamlit | ✅ Online |
| 9 | Portal RRHH | 3002 | Node/EJS | ✅ Online |
| 10 | Cotizador IA | 8505 | Streamlit | ✅ Online |
| 12 | Cartera Vencida | 8502 | Streamlit | ✅ Online |
| 13 | Scraper Precios | 8503 | Streamlit | ✅ Online |
| 14 | Evaluación 360° | 3001 | Node/EJS | 🔴 Mismo código que demo9 (nómina, no 360°) |
| 15 | Chatbot Consultas | 8506 | Streamlit | ✅ Online |
| 18 | Asistente Legal | 8512 | Streamlit | ✅ Online |

---

## Problemas Encontrados

### 🔴 Críticos
1. **demo14 = demo9** — La app en puerto 3001 es idéntica a demo9 (Sistema de Nómina). Debería ser evaluación de desempeño 360°. Código duplicado, sin diferenciación real.
2. **demo7 sin frontend** — React app sin `node_modules`. Backend FastAPI funcional. `npm install` pendiente.
3. **demo2 sin README** — Única demo sin documentación. Gerente no entiende el producto.

### 🟡 Moderados
4. **READMEs técnicos** — demo8 (227 líneas) y demo12 (puro ETL) parecen documentación de desarrollador, no material de ventas.
5. **Puerto 3000 ocupado** — Ruta CS usa el puerto asignado a demo9. demo9 movido a :3002.

### 🟢 Menores
6. **demo5, demo10, demo15** — READMEs requieren sección "Valor para el Negocio".
7. **demo3_archived** — Sigue en repo. Evaluar si eliminar completamente.

---

## READMEs — Legibilidad para C-Level

| Nivel | Demos |
|-------|-------|
| ✅ Aprobadas | demo1, demo4, demo6, demo13, demo18 |
| ⚠️ Ajustes menores | demo5, demo10, demo15 |
| ❌ Reescribir | demo8, demo12 |
| 🚫 Crear | demo2 |

---

## Próximos Pasos (Priorizados)

### Fase 1 — Bloqueantes (hoy)
- [ ] Instalar `node_modules` en demo7/frontend → `npm install`
- [ ] Corregir demo14: regenerar con lógica de evaluación 360° (no copia de nómina)
- [ ] Crear README demo2

### Fase 2 — Calidad (esta semana)
- [ ] Reescribir README demo8 y demo12 para lenguaje C-Level
- [ ] Agregar sección "Valor para el Negocio" en demo5, demo10, demo15
- [ ] Estandarizar .env.example en todas las demos

### Fase 3 — Infraestructura
- [ ] Dockerizar cada demo (Dockerfile + docker-compose.yml raíz)
- [ ] Túneles Cloudflare para URLs públicas (reemplazar IPs Tailscale)
- [ ] Script de healthcheck automático para monitorear servicios

### Fase 4 — Ventas
- [ ] Landing Page "Nexo Hub" (prompt listo en `prompt_landing_page_nexo.md`)
- [ ] Catálogo de demos en formato presentación (PPTX o PDF)
- [ ] Demo reel / video walkthrough de 3 demos estrella

---

## Comandos Rápidos

```bash
# Levantar todo
cd ~/proyectos/Demos-nexo-data
for d in demo2 demo4 demo5 demo8 demo10 demo12 demo13 demo15 demo18; do
  cd $d && ../.venv/bin/python3 -m streamlit run app.py --server.port XXXX --server.headless true &
done

# demo9
cd demo9 && PORT=3002 node src/app.js &

# demo7 backend
cd demo7/backend && .venv/bin/uvicorn main:app --host 0.0.0.0 --port 8513 &

# Verificar salud
curl -s -o /dev/null -w "%{http_code}" http://localhost:8502  # demo12
curl -s -o /dev/null -w "%{http_code}" http://localhost:8503  # demo13
curl -s -o /dev/null -w "%{http_code}" http://localhost:8504  # demo4
curl -s -o /dev/null -w "%{http_code}" http://localhost:8505  # demo10
curl -s -o /dev/null -w "%{http_code}" http://localhost:8506  # demo15
curl -s -o /dev/null -w "%{http_code}" http://localhost:8508  # demo8
curl -s -o /dev/null -w "%{http_code}" http://localhost:8510  # demo2
curl -s -o /dev/null -w "%{http_code}" http://localhost:8511  # demo5
curl -s -o /dev/null -w "%{http_code}" http://localhost:8512  # demo18
curl -s -o /dev/null -w "%{http_code}" http://localhost:3001  # demo14
curl -s -o /dev/null -w "%{http_code}" http://localhost:3002  # demo9
curl -s -o /dev/null -w "%{http_code}" http://localhost:8513  # demo7 backend
```
