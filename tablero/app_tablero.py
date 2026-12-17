import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Tablero PROYECTO-E12 | Medellín", layout="wide")
st.title("📊 Estructura Empresarial y Vocación Productiva en Medellín (2018–2022)")
st.markdown("**Equipo E12 · Análisis de Datos Básico — Estud-IA (Capa 2)**")

# 1. Cargar y limpiar datos
@st.cache_data
def cargar_datos():
    ruta = Path(__file__).resolve().parent.parent / "datos" / "Estructura_empresarial_Medellín_según_comunas_y_divisiones_de_la_CIIU_20261120.xlsx"
    df = pd.read_excel(ruta)
    df["Descripción"] = df["Descripción"].astype(str).str.strip().replace({"Sin Ciiu": "Sin CIIU"})
    df = df[df["Descripción"] != "Sin CIIU"].copy()
    
    comunas = [
        "POPULAR", "SANTA CRUZ", "MANRIQUE", "ARANJUEZ", "CASTILLA",
        "DOCE DE OCTUBRE", "ROBLEDO", "VILLA HERMOSA", "BUENOS AIRES",
        "LA CANDELARIA", "LAURELES-ESTADIO", "LA AMERICA", "SAN JAVIER",
        "EL POBLADO", "GUAYABAL", "BELEN"
    ]
    corregimientos = [
        "PALMITAS", "SAN CRISTOBAL", "ALTAVISTA", "SAN ANTONIO DE PRADO", "SANTA ELENA"
    ]
    territorios_totales = comunas + corregimientos + ["Sin georreferenciar"]
    
    for col in territorios_totales:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
        
    # Incluye 'Sin georreferenciar' para mantener comparabilidad interanual (2018-2022)
    df["Total_Medellin"] = df[territorios_totales].sum(axis=1)
    return df, comunas

df, comunas = cargar_datos()

# Filtro lateral por año
anio_sel = st.sidebar.selectbox("Selecciona el año de análisis:", sorted(df["AÑO"].unique(), reverse=True))
df_anio = df[df["AÑO"] == anio_sel]

# Tarjetas de métricas (KPIs)
total_empresas = int(df_anio["Total_Medellin"].sum())
ventas_comunas = df_anio[comunas].sum().sort_values(ascending=False)
comuna_lider = ventas_comunas.index[0]
empresas_lider = int(ventas_comunas.iloc[0])
top3_pct = (ventas_comunas.iloc[:3].sum() / ventas_comunas.sum()) * 100

col1, col2, col3 = st.columns(3)
col1.metric(f"Total Empresas Activas ({anio_sel})", f"{total_empresas:,}".replace(",", "."), "Incluye Sin georreferenciar")
col2.metric("Comuna Líder", comuna_lider, f"{empresas_lider:,} empresas".replace(",", "."))
col3.metric("Concentración Top 3 Comunas", f"{top3_pct:.1f}%".replace(".", ","), "Candelaria, Poblado y Laureles")

st.divider()

# Gráficos 1 y 2
g1, g2 = st.columns(2)

with g1:
    st.subheader(f"1. Top 10 Comunas con Mayor Tejido Empresarial ({anio_sel})")
    df_com = ventas_comunas.head(10).reset_index()
    df_com.columns = ["Comuna", "Empresas"]
    fig1 = px.bar(df_com, x="Empresas", y="Comuna", orientation="h", color="Empresas", color_continuous_scale="Blues")
    fig1.update_layout(yaxis={"categoryorder": "total ascending"}, showlegend=False, height=400)
    st.plotly_chart(fig1, use_container_width=True)

with g2:
    st.subheader(f"2. Top 10 Sectores Económicos (División CIIU - {anio_sel})")
    df_sec = (
        df_anio.groupby(["División", "Descripción"])["Total_Medellin"]
        .sum()
        .reset_index()
        .sort_values("Total_Medellin", ascending=False)
        .head(10)
    )
    df_sec["Etiqueta"] = df_sec["División"].astype(str) + " - " + df_sec["Descripción"].str.slice(0, 32) + "..."
    fig2 = px.bar(df_sec, x="Total_Medellin", y="Etiqueta", orientation="h", color="Total_Medellin", color_continuous_scale="Teal")
    fig2.update_layout(yaxis={"categoryorder": "total ascending"}, showlegend=False, height=400, yaxis_title="Sector CIIU")
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Gráficos 3 y 4
g3, g4 = st.columns(2)

with g3:
    st.subheader("3. Evolución: Sector Cuaternario (TI) vs. Comercio (2018–2022)")
    df["Div_Str"] = df["División"].astype(str).str.strip()
    df["Grupo_Sector"] = df["Div_Str"].apply(
        lambda x: "Sector Cuaternario / TI (62, 63, 72)" if x in ["62", "63", "72"]
        else ("Comercio al por menor (47)" if x == "47" else "Otros")
    )
    df_evol = df[df["Grupo_Sector"] != "Otros"].groupby(["AÑO", "Grupo_Sector"])["Total_Medellin"].sum().reset_index()
    fig3 = px.line(
        df_evol, x="AÑO", y="Total_Medellin", color="Grupo_Sector", markers=True,
        labels={"AÑO": "Año", "Total_Medellin": "Empresas Activas", "Grupo_Sector": "Sector"}
    )
    fig3.update_xaxes(dtick=1)
    fig3.update_layout(height=400)
    st.plotly_chart(fig3, use_container_width=True)

with g4:
    st.subheader("4. Variación Neta Interanual Real (2018–2022)")
    df_neta = df.groupby("AÑO")["Total_Medellin"].sum().reset_index().sort_values("AÑO")
    df_neta["Variacion_Neta"] = df_neta["Total_Medellin"].diff().fillna(0).astype(int)
    df_neta["Estado"] = df_neta["Variacion_Neta"].apply(
        lambda x: "Año base (2018)" if x == 0 else ("Expansión neta (+)" if x > 0 else "Contracción neta (-)")
    )
    fig4 = px.bar(
        df_neta, x="AÑO", y="Variacion_Neta", color="Estado", text="Variacion_Neta",
        color_discrete_map={
            "Año base (2018)": "#95a5a6",
            "Expansión neta (+)": "#2ecc71",
            "Contracción neta (-)": "#e74c3c"
        },
        labels={"AÑO": "Año", "Variacion_Neta": "Saldo Neto de Empresas"}
    )




        st.plotly_chart(fig4, use_container_width=True)
