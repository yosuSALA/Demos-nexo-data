# 🤖 Demo #1: Bot de Descarga y Conciliación SRI

**Automatice su cumplimiento tributario: Descargue y cruce facturas contra retenciones sin intervención humana.**

## 🎯 ¿Qué hace esta herramienta?
Este robot inteligente ingresa al portal del SRI, descarga todos sus comprobantes electrónicos (facturas y retenciones) y realiza un cruce automático para asegurar que cada documento tenga su respaldo correspondiente.

### 💼 Valor para el Negocio
*   **Ahorro Operativo Extremo:** Lo que a un contador le toma días, el bot lo hace en minutos.
*   **Cero Omisiones:** Identifica instantáneamente facturas que no han sido retenidas o retenciones sin factura de sustento.
*   **Reporte de Auditoría:** Genera un archivo Excel con alertas visuales (en rojo) sobre cualquier discrepancia encontrada.

---

## 🚀 Proceso Automatizado
1.  **Conexión Segura:** Login automático en el portal del SRI.
2.  **Extracción Masiva:** Descarga de archivos TXT/CSV por año y mes seleccionado.
3.  **Inteligencia de Datos:** Cruce de bases mediante Clave de Acceso y Documento Sustento.
4.  **Resultado Final:** Un reporte Excel listo para la revisión contable final.

---

## 🛠️ Detalle Técnico
*   **Navegación Robótica:** Usa Playwright para simular el comportamiento humano y evadir bloqueos simples.
*   **Procesamiento Masivo:** Capaz de manejar miles de registros mediante librerías de alto desempeño (Pandas).
*   **Tecnologías:** Python 3.10+, Playwright, Pandas, Openpyxl.

### Instalación y Uso
```bash
# 1. Instalar dependencias
pip install -r requirements.txt
playwright install chromium

# 2. Configurar credenciales en archivo .env
# RUC=179XXXXXXX001
# CLAVE=********

# 3. Ejecutar para un periodo específico
python main.py --anio 2026 --mes 3
```

---
**Nexo Data Consulting**  
*Conectamos sus datos con decisiones inteligentes.*
