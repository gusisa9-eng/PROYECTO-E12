import pandas as pd

# 1. Cargar únicamente la base de datos original en Excel de PROYECTO-E12
ruta_excel = "../datos/Estructura_empresarial_Medellín_según_comunas_y_divisiones_de_la_CIIU_20261120.xlsx"
df = pd.read_excel(ruta_excel)

# 2. Limpieza de calidad de datos
df['Descripción'] = df['Descripción'].replace({'Sin Ciiu': 'Sin CIIU'})
df_valido = df[df['Descripción'] != 'Sin CIIU'].copy()

# Identificar columnas de comunas y corregimientos
columnas_excluir = ['AÑO', 'División', 'Descripción', 'Sin georreferenciar']
comunas = [c for c in df_valido.columns if c not in columnas_excluir]
df_valido['Total_Medellin'] = df_valido[comunas].sum(axis=1)

# --- INDICADOR 1: Tasa de Crecimiento Neto Empresarial (2018 vs. 2022) ---
emp_2018 = df_valido[df_valido['AÑO'] == 2018].groupby(['División', 'Descripción'])['Total_Medellin'].sum()
emp_2022 = df_valido[df_valido['AÑO'] == 2022].groupby(['División', 'Descripción'])['Total_Medellin'].sum()

indicadores_sector = pd.DataFrame({'Empresas_2018': emp_2018, 'Empresas_2022': emp_2022}).fillna(0)
indicadores_sector['Crecimiento_Neto_%'] = (
    (indicadores_sector['Empresas_2022'] - indicadores_sector['Empresas_2018']) / 
    indicadores_sector['Empresas_2018'].replace(0, 1)
) * 100

# --- INDICADOR 2: Índice de Concentración Territorial (Top 3 Comunas en 2022) ---
df_2022 = df_valido[df_valido['AÑO'] == 2022]
totales_comuna_2022 = df_2022[comunas].sum().sort_values(ascending=False)
concentracion_top3 = (totales_comuna_2022.head(3) / totales_comuna_2022.sum()) * 100

# --- INDICADOR 3: Participación por Sector Económico en 2022 (Vocación Productiva) ---
indicadores_sector['Participacion_2022_%'] = (
    indicadores_sector['Empresas_2022'] / indicadores_sector['Empresas_2022'].sum()
) * 100

# --- INDICADOR 4: Dinamismo Sector Cuaternario (TI/I+D: CIIU 62, 63, 72) vs. Comercio (CIIU 47) ---
cuaternario = df_valido[df_valido['División'].isin([62, 63, 72])].groupby('AÑO')['Total_Medellin'].sum()
comercio = df_valido[df_valido['División'] == 47].groupby('AÑO')['Total_Medellin'].sum()
dinamismo = pd.DataFrame({
    'Sector_Cuaternario_TI': cuaternario,
    'Comercio_Tradicional_47': comercio
})

# --- COMPARACIÓN TERRITORIAL: Comunas Tradicionales vs. Comunas de Expansión (2018-2022) ---
df_2018 = df_valido[df_valido['AÑO'] == 2018]
comparacion_comunas = pd.DataFrame({
    'Total_2018': df_2018[comunas].sum(),
    'Total_2022': df_2022[comunas].sum()
})
comparacion_comunas['Variacion_%'] = (
    (comparacion_comunas['Total_2022'] - comparacion_comunas['Total_2018']) / 
    comparacion_comunas['Total_2018'].replace(0, 1)
) * 100

# --- MOSTRAR RESULTADOS ---
print("=== 1. TOP 5 SECTORES CON MAYOR PARTICIPACIÓN EN 2022 ===")
print(indicadores_sector.sort_values(by='Empresas_2022', ascending=False).head(5).round(2))

print("\n=== 2. ÍNDICE DE CONCENTRACIÓN TERRITORIAL (TOP 3 COMUNAS 2022) ===")
print(concentracion_top3.round(2))

print("\n=== 3. EVOLUCIÓN SECTOR CUATERNARIO VS. COMERCIO TRADICIONAL (2018-2022) ===")
print(dinamismo)

print("\n=== 4. CRECIMIENTO POR COMUNA (2018 VS. 2022) ===")
print(comparacion_comunas.sort_values(by='Total_2022', ascending=False).round(2))
