# 📑 Demo #6: Automatización de Anexos SRI (ATS)

**Cumplimiento tributario sin complicaciones: Transforme sus registros de compras en archivos listos para el SRI en segundos.**

## 🎯 ¿Qué hace esta herramienta?
Este sistema automatiza la creación del **Anexo Transaccional Simplificado (ATS)** requerido por el SRI en Ecuador. Valida automáticamente sus facturas de compra, detecta errores antes de subirlas al portal y genera el archivo XML oficial.

### 💼 Valor para el Negocio
*   **Cero Multas:** Validador interno que detecta RUCs inválidos o errores en retenciones antes del envío.
*   **Productividad:** Elimina la carga manual de datos en el software DIMM o portales lentos.
*   **Transparencia:** Genera un reporte Excel de errores para que su equipo contable corrija solo lo necesario.

---

## 🚀 Proceso Automatizado
1.  **Lectura de Datos:** Importa automáticamente sus registros de compras.
2.  **Validación Inteligente:** Verifica reglas del SRI (RUC de 13 dígitos, cálculo exacto de IVA y retenciones).
3.  **Generación de Archivos:**
    *   ✅ **Archivo XML:** Listo para cargar al portal del SRI.
    *   ❌ **Reporte de Errores:** Listado en Excel con los motivos exactos de rechazo (RUC errado, monto mal calculado, etc.).

---

## 🛠️ Detalle Técnico
*   **Motor de Reglas:** Validaciones tributarias actualizadas para Ecuador.
*   **Salida Estándar:** Generación de XML bajo el esquema XSD oficial del SRI.
*   **Tecnologías:** Python 3.10+, Pandas, ElementTree XML.

### Instalación y Uso
```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Generar ATS
python main.py
```

---
**Nexo Data Consulting**  
*Conectamos sus datos con decisiones inteligentes.*
