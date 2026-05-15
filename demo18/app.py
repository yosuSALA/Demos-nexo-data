"""
Demo #18: Asistente Legal Laboral (Ecuador)
Nexo Data Consulting — Estética Dark Premium
"""

import streamlit as st
import pandas as pd
from logic import liquidacion_total

# ── Configuracion de pagina ───────────────────────────────────
st.set_page_config(
    page_title="Asistente Legal Laboral — Nexo Data",
    page_icon="⚖️",
    layout="wide",
)

# ── Estilos globales Premium ──────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700&family=Outfit:wght@300;600&display=swap');

    .stApp {
        background: radial-gradient(circle at top right, #1e293b, #0f172a);
        color: #f8fafc;
        font-family: 'Outfit', sans-serif;
    }

    [data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.95);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    div[data-testid="stMetricValue"] {
        color: #fbbf24 !important;
        font-family: 'Inter', sans-serif;
    }
    
    .stMetric {
        background: rgba(255, 255, 255, 0.03);
        padding: 15px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }

    h1, h2, h3 { color: #f1f5f9; font-weight: 600 !important; }
    hr { border-color: rgba(255, 255, 255, 0.1) !important; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.title("Parámetros")
    st.image("https://img.icons8.com/fluency/96/law.png", width=80)
    st.divider()
    motivo = st.selectbox(
        "Motivo de salida",
        ["Renuncia / Desahucio", "Despido Intempestivo", "Fin de Contrato", "Visto Bueno"]
    )
    sbu = st.number_input("Salario Básico Unificado (SBU)", value=460.0)
    st.divider()
    st.caption("Normativa: Código de Trabajo Ecuador 2026")

# ── Header ───────────────────────────────────────────────────
st.title("⚖️ Asistente de Liquidación Laboral")
st.markdown("Calculadora inteligente para desvinculaciones según la ley ecuatoriana.")

# ── Formulario de Entrada ────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("Datos del Colaborador")
    nombre = st.text_input("Nombre del Empleado", "Juan Pérez")
    ultimo_sueldo = st.number_input("Último Sueldo Percibido ($)", value=850.0)
    años_servicio = st.number_input("Años completos de servicio", value=4, min_value=0)
    meses_d4 = st.slider("Meses acumulados para Décimo Cuarto", 0, 12, 8)

with col2:
    st.subheader("Historial de Ingresos (Últimos 12 meses)")
    # Simulamos historial para demo
    sueldos_hist = [ultimo_sueldo] * 12
    df_sueldos = pd.DataFrame({"Mes": range(1, 13), "Sueldo": sueldos_hist})
    edited_df = st.data_editor(df_sueldos, hide_index=True, use_container_width=True)
    sueldos_finales = edited_df["Sueldo"].tolist()

# ── Procesamiento ────────────────────────────────────────────
data_input = {
    "historial_sueldos": sueldos_finales,
    "meses_acumulados_d4": meses_d4,
    "ultimo_sueldo": ultimo_sueldo,
    "años_servicio": años_servicio,
    "motivo": motivo
}

res = liquidacion_total(data_input)

# ── Resultados ───────────────────────────────────────────────
st.divider()
st.header("Resumen de Liquidación")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Décimo Tercero", f"${res['decimo_tercero']:,.2f}")
m2.metric("Décimo Cuarto", f"${res['decimo_cuarto']:,.2f}")
m3.metric("Vacaciones", f"${res['vacaciones']:,.2f}")
m4.metric("Indemnizaciones", f"${res['indemnizaciones']:,.2f}")

st.markdown(f"""
<div style="background: rgba(251, 191, 36, 0.1); padding: 20px; border-radius: 12px; border: 1px solid #fbbf24; text-align: center; margin-top: 20px;">
    <h2 style="margin: 0; color: #fbbf24;">TOTAL A RECIBIR: ${res['total']:,.2f}</h2>
</div>
""", unsafe_allow_html=True)

# ── Generación de Documento ──────────────────────────────────
st.divider()
st.subheader("Generación de Documentos")
if st.button("📄 Generar Borrador Acta de Finiquito", type="primary"):
    st.info(f"Generando documento legal para {nombre}... (Simulado)")
    st.download_button("Descargar Acta (PDF)", "Contenido simulado del acta", file_name=f"acta_finiquito_{nombre}.pdf")
