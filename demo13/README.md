# 🕵️ Demo #13: Monitor de Inteligencia Competitiva (Precios)

**Anticípese al mercado: Compare automáticamente sus precios contra la competencia y proteja su margen de ventas.**

## 🎯 ¿Qué hace esta herramienta?
Este sistema extrae automáticamente los precios de sus competidores directos, los cruza con su catálogo interno y detecta dónde está perdiendo competitividad o dónde tiene oportunidad de subir precios.

### 💼 Valor para el Negocio
*   **Vigilancia 24/7:** Rastreo automático de sitios web de la competencia.
*   **Detección de Fugas:** Alertas inmediatas cuando un competidor baja precios en sus productos estrella.
*   **Impacto Económico:** Cálculo estimado de pérdida de ventas basada en la brecha de precio.

---

## 🖥️ Interfaz del Usuario (Dashboard)
El tablero interactivo permite a la gerencia:
1.  **Visualizar Alertas:** Identificar SKU críticos donde la competencia es significativamente más barata.
2.  **Analizar Diferencias:** Gráficos de distribución para entender si el mercado está al alza o a la baja.
3.  **Simular Escenarios:** Ajuste el volumen de ventas estimado para ver el impacto financiero total de los cambios de precio.

---

## 🛠️ Detalle Técnico
*   **Recolección de Datos:** Scraper avanzado (Playwright) capaz de navegar sitios complejos.
*   **Motor de Alertas:** Umbrales porcentuales configurables para disparar notificaciones.
*   **Tecnologías:** Python 3.10+, Streamlit, Plotly, BeautifulSoup/Playwright.

### Instalación y Uso
```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Instalar navegador de scraping (opcional)
playwright install chromium

# 3. Iniciar Dashboard
streamlit run app.py
```

---
**Nexo Data Consulting**  
*Conectamos sus datos con decisiones inteligentes.*
