# TAREAS PENDIENTES — Nexo Data Consulting
> Fecha: 2026-05-15 14:30 | Meta: Portafolio listo para propuesta a clientes

---

## ✅ COMPLETADO HOY (Auditoría Hermes AI)

- [x] Limpieza: eliminados 7 directorios duplicados (demo 4, 8, 9, 10, 12, 13, 15 con espacios)
- [x] demo1: .venv instalado, playwright funcional
- [x] demo2: código probado, online en puerto 8510. **Falta README.**
- [x] demo5: código probado, online en puerto 8511
- [x] demo7: backend FastAPI online en puerto 8513. **Falta frontend (npm install).**
- [x] demo18: .venv instalado, online en puerto 8512
- [x] 12/12 servicios web responden HTTP 200
- [x] Auditoría de READMEs completada (ver INFORME_AUDITORIA.md)
- [x] Sintaxis de todos los entry points verificada (sin errores)

---

## 🔴 BLOQUEANTES CRÍTICOS (sin esto no hay propuesta)

### Demo #14 — Evaluación de Desempeño 360°
- [ ] **URGENTE:** Código actual es copia de demo9 (Sistema Nómina EC). No tiene evaluación 360°.
- [ ] Regenerar con lógica real: encuestas, radar chart, resultados individuales
- **Responsable:** Andrés / Josue
- **Estado actual:** 🔴 Código incorrecto

### Demo #7 — Envío Masivo de Reportes (Frontend)
- [ ] Instalar dependencias: `cd demo7/frontend && npm install`
- [ ] Probar frontend React + Vite (puerto 5173)
- **Responsable:** Josue
- **Estado actual:** 🟡 Backend OK, sin frontend

---

## 🟡 EN PROGRESO (requieren cierre)

### Demo #1 — Bot de Descarga y Cruce SRI
- [x] Simplificar README para gerentes
- [ ] Modularizar código para descargas masivas por rango de fechas
- [ ] Implementar manejo automático de errores
- **Responsable:** [CHACHA] / Josue

### Demo #3 — Reporte PDF Automático Mensual
- [ ] Estandarizar motor de plantillas HTML
- [ ] Hacer generador multi-empresa (no hardcoded)
- **Responsable:** Josue

---

## ✅ REVISIÓN Y PULIDO

### READMEs — Legibilidad para C-Level

| Demo | Estado | Acción |
|------|--------|--------|
| #1, #4, #6, #13, #18 | ✅ Aprobado | Listo |
| #5, #10, #15 | ⚠️ Ajustar | Agregar sección "Valor para el Negocio" |
| #8, #12 | ❌ Reescribir | Lenguaje muy técnico, parece docs de dev |
| #2 | 🚫 Crear | No existe README |

### UI / Dark Mode
| #4, #10, #12, #13, #15 | ✅ Hecho | Dark Mode Premium aplicado |
| #2, #5 | 🟡 Pendiente | Verificar consistencia con resto |

---

## 🐳 INFRAESTRUCTURA

### Dockerización
- [ ] Crear `Dockerfile` estándar para cada demo
- [ ] Definir `docker-compose.yml` en raíz del repo
- [ ] Probar stack completo levantando todos los servicios
- **Responsable:** Nexo Team

### Cloudflare Tunnels (acceso público clientes)
| Demo | Puerto | Subdominio | Estado |
|------|--------|------------|--------|
| #4 | 8504 | demo4.nexodata.com.ec | ⏳ |
| #8 | 8508 | demo8.nexodata.com.ec | ⏳ |
| #9 | 3002 | demo9.nexodata.com.ec | ⏳ |
| #10 | 8505 | demo10.nexodata.com.ec | ⏳ |
| #12 | 8502 | demo12.nexodata.com.ec | ⏳ |
| #13 | 8503 | demo13.nexodata.com.ec | ⏳ |
| #14 | 3001 | demo14.nexodata.com.ec | ⏳ |
| #15 | 8506 | demo15.nexodata.com.ec | ⏳ |

---

## 📋 CHECKLIST FINAL — "Listo para propuesta a clientes"

- [ ] Demo #14: flujo 360° real (no copia de demo9)
- [ ] Demo #7: frontend React funcional
- [ ] Demo #2: README creado
- [ ] Demo #1: modular y sin errores
- [ ] Demo #3: multi-empresa
- [ ] READMEs #5, #8, #10, #12, #15 actualizados
- [ ] Landing Page Nexo Hub publicada
- [ ] Todas las demos auditadas estética Dark Mode
- [ ] Dockerización completa
- [ ] Tunnels Cloudflare activos
- [ ] Catálogo de demos actualizado con URLs finales

> **Regla:** No presentar propuesta a cliente hasta que los ítems del checklist final estén todos marcados.
