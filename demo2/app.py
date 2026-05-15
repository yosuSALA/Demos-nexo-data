"""
Demo #2: Dashboard Ejecutivo Financiero (P&L, Burn Rate, EBITDA)
Nexo Data Consulting — Estética Dark Premium
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import date

# ── Configuracion de pagina ───────────────────────────────────
st.set_page_config(
    page_title="Dashboard Ejecutivo Financiero",
    page_icon="📈",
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
        color: #38bdf8 !important;
        font-family: 'Inter', sans-serif;
    }
    
    .stMetric {
        background: rgba(255, 255, 255, 0.03);
        padding: 15px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }

    h1, h2, h3 {
        color: #f1f5f9;
        font-weight: 600 !important;
        letter-spacing: -0.02em;
    }

    hr { border-color: rgba(255, 255, 255, 0.1) !important; }
</style>
""", unsafe_allow_html=True)

# ── Datos Mock ───────────────────────────────────────────────
@st.cache_data
def get_data():
    meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    data = {
        "Mes": meses,
        "Ingresos": [120000, 135000, 110000, 150000, 165000, 140000, 155000, 170000, 185000, 160000, 190000, 210000],
        "Gastos": [95000, 100000, 105000, 110000, 115000, 120000, 118000, 122000, 125000, 120000, 128000, 130000],
    }
    df = pd.DataFrame(data)
    df["EBITDA"] = df["Ingresos"] - df["Gastos"]
    df["Margen_EBITDA"] = (df["EBITDA"] / df["Ingresos"] * 100).round(1)
    return df

df = get_data()

# ── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.title("Control Financiero")
    st.image("https://img.icons8.com/fluency/96/000000/financial-growth-analysis.png", width=80)
    st.divider()
    st.selectbox("Empresa", ["Nexo Data Consulting", "Fiducia Group", "Global Logistics"])
    st.selectbox("Periodo", ["2026", "2025"])
    st.divider()
    st.info("Datos proyectados basados en tendencia actual.")

# ── Header ───────────────────────────────────────────────────
st.title("Dashboard Ejecutivo Financiero")
st.caption(f"Cierre preliminar: {date.today().strftime('%B %Y')}")

# ── Métricas Top ─────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

ingresos_totales = df["Ingresos"].sum()
gastos_totales = df["Gastos"].sum()
ebitda_total = df["EBITDA"].sum()
burn_rate = df["Gastos"].mean()

c1.metric("Ingresos Anuales", f"${ingresos_totales:,.0f}", delta="+12%")
c2.metric("EBITDA Total", f"${ebitda_total:,.0f}", delta="+5.2%")
c3.metric("Burn Rate Mensual", f"${burn_rate:,.0f}", delta="-2%", delta_color="inverse")
c4.metric("Margen Promedio", f"{df['Margen_EBITDA'].mean():.1f}%")

st.divider()

# ── Gráficos ──────────────────────────────────────────────────
col_pnl, col_ebitda = st.columns([2, 1])

with col_pnl:
    st.subheader("Estado de Pérdidas y Ganancias (P&L)")
    fig_pnl = go.Figure()
    fig_pnl.add_trace(go.Scatter(x=df["Mes"], y=df["Ingresos"], name="Ingresos", line=dict(color="#38bdf8", width=3)))
    fig_pnl.add_trace(go.Scatter(x=df["Mes"], y=df["Gastos"], name="Gastos", line=dict(color="#f43f5e", width=3)))
    fig_pnl.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=20, b=20, l=20, r=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_pnl, use_container_width=True)

with col_ebitda:
    st.subheader("EBITDA por Mes")
    fig_ebitda = px.bar(df, x="Mes", y="EBITDA", color="EBITDA", color_continuous_scale="Blues")
    fig_ebitda.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=20, b=20, l=20, r=20),
        coloraxis_showscale=False
    )
    st.plotly_chart(fig_ebitda, use_container_width=True)

# ── Tabla de Detalle ──────────────────────────────────────────
st.divider()
st.subheader("Detalle Mensual")
st.dataframe(df, use_container_width=True, hide_index=True)
