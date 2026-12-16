# Tablero de Control — PROYECTO-E12

### 1. 📊 Power BI Desktop (Matriz Ejecutiva y Detalle Territorial)
* **Archivo editable (.pbix):** [`PROYECTO ESTUDIA E-12.pbix`](./PROYECTO%20ESTUDIA%20E-12.pbix)
* **Vista rápida sin instalar software:** [`PROYECTO ESTUDIA E-12.pdf`](./PROYECTO%20ESTUDIA%20E-12.pdf)
* **Contenido:** Matriz cruzada por Sector Económico (CIIU), Año (2018–2022) y Territorio con niveles desplegables (`+`/`-`), más tarjetas de totales y participación urbana/rural.

### 2. 🌐 Looker Studio / Data Studio (Consulta Web)
* **Enlace público del tablero:** [Ver informe en Looker Studio](https://datastudio.google.com/reporting/d27efa3e-e0b7-424e-b58b-8a84ae6779db)
* **Respaldo en PDF:** [`GRAFICOS CALCULO INDICADORES DIC 3 2026.pdf`](./GRAFICOS%20CALCULO%20INDICADORES%20DIC%203%202026.pdf)

### 3. 💻 Aplicación Web en Streamlit (Dashboard en Python)
* **Código fuente:** [`app_tablero.py`](./app_tablero.py) (desarrollado en Python con Streamlit y Plotly).

## Visualizaciones incluidas
1. **Tarjetas de control (KPIs):** Total de empresas activas por año, comuna líder y porcentaje de concentración en el Top 3 territorial.
2. **Ranking territorial (Barras horizontales):** Top 10 comunas con mayor densidad empresarial.
3. **Vocación productiva (Barras horizontales):** Top 10 divisiones CIIU con mayor participación en Medellín.
4. **Comparativa de dinamismo (Líneas 2018–2022):** Evolución del Sector Cuaternario (TI / I+D) frente al Comercio tradicional.

## Cómo ejecutar el tablero localmente
```bash
pip install streamlit pandas openpyxl plotly
streamlit run tablero/app_tablero.py
```

## Capturas de pantalla
**Vista en Looker Studio:**
<img width="1600" height="900" alt="image" src="https://github.com/user-attachments/assets/ee52f4ff-eaf3-4701-8819-66b41da77dfb" />

**Vista en Power BI Desktop:**
<img width="1600" height="900" alt="image" src="https://github.com/user-attachments/assets/d2c7cc0c-c534-4fb3-bd66-2acd68c07197" />



