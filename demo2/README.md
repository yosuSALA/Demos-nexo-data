# 📊 Demo #2: Dashboard Ejecutivo Financiero

**Tome decisiones con datos, no con intuición: Visualice la salud financiera de su empresa en una sola pantalla.**

## 🎯 ¿Qué hace esta herramienta?

Un panel de control ejecutivo que transforma los números de su contabilidad en gráficos claros y accionables. Diseñado para gerentes generales y dueños de empresa que necesitan respuestas inmediatas, no hojas de cálculo interminables.

### 💼 Valor para el Negocio

- **Visibilidad Total:** Vea sus ganancias, gastos y flujo de caja en tiempo real, sin depender de reportes semanales del contador.
- **Alertas Tempranas:** Detecte desviaciones en su presupuesto antes de que se conviertan en crisis de caja.
- **Decisiones Ágiles:** Compare meses, productos y sucursales con un solo clic. Identifique qué vende, qué gasta y qué puede optimizar.
- **Listo para Inversionistas:** Genere visualizaciones profesionales de P&L, Burn Rate y EBITDA para presentar a bancos, socios o juntas directivas.

---

## 📈 Métricas que Visualiza

| Indicador | ¿Qué significa para su negocio? |
|-----------|--------------------------------|
| **P&L (Ganancias y Pérdidas)** | ¿Está ganando o perdiendo dinero este mes? Desglose por categoría. |
| **Burn Rate** | ¿A qué velocidad gasta su efectivo? ¿Cuántos meses le quedan? |
| **EBITDA** | ¿Cuál es la ganancia real de su operación, sin contar impuestos ni deuda? |
| **Top Productos** | ¿Qué productos o servicios generan más utilidad? |
| **Tendencia Mensual** | ¿Está mejorando o empeorando respecto al mes pasado? |

---

## 🚀 Acceso Rápido

> **Demo en vivo:** [http://100.108.226.8:8510](http://100.108.226.8:8510)
>
> Conéctese a la red Tailscale de Nexo Data para acceder.

---

## 🛠️ Para el Equipo Técnico

- **Stack:** Python + Streamlit + Pandas + Plotly
- **Instalación:**
```bash
cd demo2
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/streamlit run app.py --server.port 8510
```
- **Datos:** Mock data generada con Faker. Para producción, conectar a base de datos contable.
- **Personalización:** Modificar `app.py` para ajustar categorías de P&L y moneda (USD por defecto).

---

**Nexo Data Consulting**
*Conectamos tus datos con decisiones inteligentes.*
Guayaquil, Ecuador · 2026
