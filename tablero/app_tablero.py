import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Tablero PROYECTO-E12 | Medellín", layout="wide")
st.title("📊 Estructura Empresarial y Vocación Productiva en Medellín (2018–2022)")
st.markdown("**Equipo E12 · Análisis de Datos Básico — Estud-IA (Capa 2)**")

# 1. Cargar y limpiar datos
@st.cache_data
def cargar_datos():
    ruta = "../datos/Estructura_empresarial_Medellín_según_comunas_y_divisiones_de_la_CIIU_20261120.xlsx"
    df = pd.read_excel(ruta)
    df['Descripción'] = df['Descripción'].replace({'Sin Ciiu': 'Sin CIIU'})
    df = df[df['Descripción'] != 'Sin CIIU'].copy()
    columnas_excluir = ['AÑO', 'División', 'Descripción', 'Sin georreferenciar']
    comunas = [c for c in df.columns if c not in columnas_excluir]
    df['Total_Medellin'] = df[comunas].sum(axis=1)
    return df, comunas

df, comunas = cargar_datos()

# Filtro lateral por año
anio_sel = st.sidebar.selectbox("Selecciona el año de análisis:", sorted(df['AÑO'].unique(), reverse=True))
df_anio = df[df['AÑO'] == anio_sel]

# --- TARJETAS DE MÉTRICAS PRINCIPALES ---
total_empresas = int(df_anio['Total_Medellin'].sum())
totales_comuna = df_anio[comunas].sum().sort_values(ascending=False)
comuna_lider = totales_comuna.index[0]
pct_top3 = (totales_comuna.head(3).sum() / total_empresas) * 100

col1, col2, col3 = st.columns(3)
col1.metric(f"Total Empresas Activas ({anio_sel})", f"{total_empresas:,}")
col2.metric("Comuna Líder", comuna_lider, f"{int(totales_comuna.iloc[0]):,} empresas")
col3.metric("Concentración Top 3 Comunas", f"{pct_top3:.1f}%", "La Candelaria, El Poblado, Laureles")

st.divider()

# --- GRÁFICOS DE LOS 4 INDICADORES ---
c1, c2 = st.columns(2)

with c1:
    st.subheader(f"1. Densidad Empresarial por Comuna ({anio_sel})")
    df_comunas_plot = totales_comuna.reset_index()
    df_comunas_plot.columns = ['Comuna', 'Empresas']
    fig_comunas = px.bar(df_comunas_plot.head(10), x='Empresas', y='Comuna', orientation='h',
                         color='Empresas', color_continuous_scale='Blues')
    fig_comunas.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig_comunas, use_container_width=True)

with c2:
    st.subheader(f"2. Top 10 Sectores Económicos CIIU ({anio_sel})")
    top_sectores = df_anio.groupby('Descripción')['Total_Medellin'].sum().sort_values(ascending=False).head(10).reset_index()
    top_sectores['Descripción_Corta'] = top_sectores['Descripción'].str.slice(0, 35) + "..."
    fig_sectores = px.bar(top_sectores, x='Total_Medellin', y='Descripción_Corta', orientation='h',
                          color='Total_Medellin', color_continuous_scale='Teal')
    fig_sectores.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig_sectores, use_container_width=True)

st.divider()

# --- EVOLUCIÓN TEMPORAL (2018-2022) ---
st.subheader("3. Evolución Sector Cuaternario / TI (CIIU 62, 63, 72) vs. Comercio (CIIU 47)")
cuaternario = df[df['División'].isin([62, 63, 72])].groupby('AÑO')['Total_Medellin'].sum().reset_index()
cuaternario['Sector'] = 'Sector Cuaternario (TI / I+D)'

comercio = df[df['División'] == 47].groupby('AÑO')['Total_Medellin'].sum().reset_index()
comercio['Sector'] = 'Comercio al por menor (CIIU 47)'

df_evolucion = pd.concat([cuaternario, comercio])
fig_linea = px.line(df_evolucion, x='AÑO', y='Total_Medellin', color='Sector', markers=True)
fig_linea.update_xaxes(dtick=1)
st.plotly_chart(fig_linea, use_container_width=True)
