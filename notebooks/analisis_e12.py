import pandas as pd
import numpy as np
from pathlib import Path

# 1. Carga de datos oficiales
ruta_base = Path(__file__).resolve().parent.parent
archivo_excel = ruta_base / "datos" / "Estructura_empresarial_Medellín_según_comunas_y_divisiones_de_la_CIIU_20261120.xlsx"
df = pd.read_excel(archivo_excel)

# 2. Limpieza y estandarización
df["Descripción"] = df["Descripción"].astype(str).str.strip().replace({"Sin Ciiu": "Sin CIIU"})
df_limpio = df[df["Descripción"] != "Sin CIIU"].copy()

comunas = [
    "POPULAR", "SANTA CRUZ", "MANRIQUE", "ARANJUEZ", "CASTILLA",
    "DOCE DE OCTUBRE", "ROBLEDO", "VILLA HERMOSA", "BUENOS AIRES",
    "LA CANDELARIA", "LAURELES-ESTADIO", "LA AMERICA", "SAN JAVIER",
    "EL POBLADO", "GUAYABAL", "BELEN"
]
corregimientos = [
    "PALMITAS", "SAN CRISTOBAL", "ALTAVISTA", "SAN ANTONIO DE PRADO", "SANTA ELENA"
]
columnas_georref = comunas + corregimientos
columnas_territorio = columnas_georref + ["Sin georreferenciar"]

for col in columnas_territorio:
    df_limpio[col] = pd.to_numeric(df_limpio[col], errors="coerce").fillna(0)

# Total municipal real (incluye 'Sin georreferenciar' para evitar ruptura metodológica en 2021)
df_limpio["Total_Medellin"] = df_limpio[columnas_territorio].sum(axis=1)
# Total georreferenciado (solo comunas y corregimientos)
df_limpio["Total_Georreferenciado"] = df_limpio[columnas_georref].sum(axis=1)

# 3. Indicador 1: Evolución y variación neta anual de Medellín (2018-2022)
evolucion_anual = (
    df_limpio.groupby("AÑO")[["Total_Medellin", "Total_Georreferenciado", "Sin georreferenciar"]]
    .sum()
    .reset_index()
    .sort_values("AÑO")
)
evolucion_anual["Variacion_Neta_Real"] = evolucion_anual["Total_Medellin"].diff()

# 4. Indicador 2: Crecimiento sectorial 2018 vs. 2022 (con control de base cero)
pivote_sector = (
    df_limpio[df_limpio["AÑO"].isin([2018, 2022])]
    .pivot_table(index=["División", "Descripción"], columns="AÑO", values="Total_Medellin", aggfunc="sum")
    .fillna(0)
    .reset_index()
)

def calcular_crecimiento(fila):
    base_2018 = fila[2018]
    final_2022 = fila[2022]
    if base_2018 == 0:
        return "No calculable"
    variacion = ((final_2022 - base_2018) / base_2018) * 100
    return f"{variacion:.2f}%"

pivote_sector["Crecimiento_2018_2022"] = pivote_sector.apply(calcular_crecimiento, axis=1)

# 5. Indicador 3: Concentración territorial Top 3 comunas (2022)
df_2022 = df_limpio[df_limpio["AÑO"] == 2022]
ranking_comunas = df_2022[comunas].sum().sort_values(ascending=False)
concentracion_top3 = (ranking_comunas.iloc[:3].sum() / ranking_comunas.sum()) * 100

print("=== EVOLUCIÓN TOTAL MEDELLÍN (INCLUYE SIN GEORREFERENCIAR) ===")
print(evolucion_anual.to_string(index=False))
print(f"\nTotal Medellín 2022 (con Sin georreferenciar): {int(df_2022['Total_Medellin'].sum()):,}")
print(f"Total Georreferenciado 2022 (comunas + corregimientos): {int(df_2022['Total_Georreferenciado'].sum()):,}")
print(f"Concentración Top 3 Comunas (2022): {concentracion_top3:.1f}%")
print("\n=== CRECIMIENTO SECTORIAL 2018 vs. 2022 (MUESTRA) ===")
print(pivote_sector.head(10).to_string(index=False))
