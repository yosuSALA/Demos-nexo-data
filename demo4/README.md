# 🏦 Demo #4: Asistente de Conciliación Bancaria

**Optimice su cierre contable eliminando horas de cruce manual entre bancos y libros mayores.**

## 🎯 ¿Qué hace esta herramienta?
Este asistente automatiza el proceso de **conciliación bancaria**. Compara instantáneamente miles de registros contables contra sus estados de cuenta bancarios, identificando coincidencias exactas y alertando sobre discrepancias.

### 💼 Valor para el Negocio
*   **Ahorro de Tiempo:** Cruce de datos en segundos, no en días.
*   **Reducción de Errores:** Elimina el error humano en la identificación de centavos o fechas.
*   **Control Total:** Visibilidad inmediata de cheques en tránsito, comisiones no registradas y depósitos pendientes.

---

## 🖥️ Interfaz del Usuario (Dashboard)
La herramienta cuenta con un tablero interactivo que permite:
1.  **Cargar datos** con un clic.
2.  **Visualizar métricas clave**: Tasa de éxito de conciliación, montos pendientes y diferencias.
3.  **Analizar desviaciones**: Gráficos automáticos que muestran por qué los datos no cuadran (errores de fecha, montos faltantes, etc.).
4.  **Descargar Reportes**: Obtenga un archivo Excel listo con 3 pestañas (Conciliados, Faltantes en Banco, No Registrados en Contabilidad).

---

## 🛠️ Detalle Técnico (Para TI)
El sistema utiliza un motor de búsqueda inteligente con las siguientes reglas:
*   **Match por Monto:** Coincidencia exacta de valores.
*   **Ventana de Tiempo:** Tolerancia configurable (default ±3 días).
*   **Tecnologías:** Python 3.10+, Streamlit (UI), Pandas (Procesamiento), Openpyxl (Excel).

### Instalación y Uso
```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Iniciar Dashboard
streamlit run app.py
```

---
**Nexo Data Consulting**  
*Conectamos sus datos con decisiones inteligentes.*
