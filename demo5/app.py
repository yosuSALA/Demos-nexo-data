"""
Demo #5: Dashboard de Ventas en Tiempo Real (Guayaquil)
Nexo Data Consulting — Estética Dark Premium
"""

import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime

# ── Configuracion de pagina ───────────────────────────────────
st.set_page_config(
    page_title="Dashboard de Ventas GYE",
    page_icon="🛍️",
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

# ── Carga de Datos ───────────────────────────────────────────
DB_PATH = Path(__file__).parent / "ventas_gye.db"

def load_data():
    if not DB_PATH.exists():
        return None
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM ventas", conn)
    conn.close()
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df

df = load_data()

# ── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.title("Ventas en Vivo")
    st.image("https://img.icons8.com/fluency/96/000000/shopping-cart.png", width=80)
    st.divider()
    if st.button("🔄 Actualizar Datos"):
        st.rerun()
    st.divider()
    if df is not None:
        st.success(f"Última venta: {df['timestamp'].max().strftime('%H:%M:%S')}")
    else:
        st.warning("No se encontró base de datos. Ejecute generador_ventas.py primero.")

# ── Header ───────────────────────────────────────────────────
st.title("Dashboard de Ventas — Guayaquil")
if df is None:
    st.info("Por favor, ejecute `python generador_ventas.py --seed-only` para generar datos de prueba.")
    st.stop()

# ── Métricas Top ─────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

total_ventas = df["total"].sum()
num_facturas = len(df)
ticket_promedio = total_ventas / num_facturas if num_facturas > 0 else 0
mejor_categoria = df.groupby("categoria")["total"].sum().idxmax()

c1.metric("Ventas Totales", f"${total_ventas:,.2f}")
c2.metric("Total Facturas", f"{num_facturas:,}")
c3.metric("Ticket Promedio", f"${ticket_promedio:,.2f}")
c4.metric("Categoría Líder", mejor_categoria)

st.divider()

# ── Fila 1: Tendencia y Mapa ──────────────────────────────────
col_trend, col_map = st.columns([2, 1.2])

with col_trend:
    st.subheader("Tendencia de Ventas Diarias")
    df_trend = df.groupby(df["timestamp"].dt.date)["total"].sum().reset_index()
    fig_trend = px.line(df_trend, x="timestamp", y="total", line_shape="spline", markers=True)
    fig_trend.update_traces(line_color="#38bdf8", fill='tozeroy')
    fig_trend.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_trend, use_container_width=True)

with col_map:
    st.subheader("Ubicación de Ventas (GYE)")
    # Agrupar por zona para el mapa
    df_map = df.groupby(["zona", "zona_lat", "zona_lon"])["total"].sum().reset_index()
    fig_map = px.scatter_mapbox(
        df_map, lat="zona_lat", lon="zona_lon", size="total", color="total",
        hover_name="zona", size_max=30, zoom=11,
        mapbox_style="carto-darkmatter"
    )
    fig_map.update_layout(margin=dict(t=0, b=0, l=0, r=0))
    st.plotly_chart(fig_map, use_container_width=True)

st.divider()

# ── Fila 2: Categorías y Vendedores ───────────────────────────
col_cat, col_vend = st.columns(2)

with col_cat:
    st.subheader("Ventas por Categoría")
    df_cat = df.groupby("categoria")["total"].sum().reset_index()
    fig_cat = px.pie(df_cat, values="total", names="categoria", hole=0.5, color_discrete_sequence=px.colors.qualitative.Pastel)
    fig_cat.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", showlegend=True)
    st.plotly_chart(fig_cat, use_container_width=True)

with col_vend:
    st.subheader("Desempeño de Vendedores")
    df_vend = df.groupby("vendedor_nombre")["total"].sum().sort_values(ascending=True).reset_index()
    fig_vend = px.bar(df_vend, x="total", y="vendedor_nombre", orientation="h", color="total", color_continuous_scale="Viridis")
    fig_vend.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_vend, use_container_width=True)

# ── Tabla de Recientes ────────────────────────────────────────
st.divider()
st.subheader("Últimas 10 Transacciones")
st.dataframe(
    df.sort_values("timestamp", ascending=False).head(10)[["factura_id", "hora", "vendedor_nombre", "producto", "total", "metodo_pago"]],
    use_container_width=True, hide_index=True
)
