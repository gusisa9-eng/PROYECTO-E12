# Bitácora metodológica — PROYECTO-E12

Registro cronológico de las decisiones técnicas, hallazgos de calidad de datos y ajustes realizados durante el desarrollo del proyecto.

## Decisiones clave

### 1. Uso exclusivo de fuentes oficiales agregadas
* **Qué se decidió:** Trabajar únicamente con los registros agregados oficiales de la Cámara de Comercio de Medellín para Antioquia (2018–2022) sin incorporar datos sintéticos o inventados.
* **Por qué:** Garantizar la veracidad e integridad de los indicadores territoriales y sectoriales, evitando distorsionar el análisis con variables individuales (ingresos o activos) que no están presentes en la fuente pública.

### 2. Estandarización y filtrado de registros sin clasificación CIIU
* **Qué se decidió:** Homologar la etiqueta `"Sin Ciiu"` (reportada en 2021) a `"Sin CIIU"` y excluir dicha categoría del cálculo de participación y crecimiento sectorial.
* **Por qué:** Evitar la duplicidad de categorías por diferencias tipográficas y enfocar los indicadores de vocación productiva en actividades económicas debidamente clasificadas.

### 3. Tratamiento de corregimientos rurales (2018–2020 vs. 2021–2022)
* **Qué se decidió:** Conservar los valores en `0` de los cinco corregimientos (`PALMITAS`, `SAN CRISTOBAL`, `ALTAVISTA`, `SAN ANTONIO DE PRADO`, `SANTA ELENA`) para el periodo 2018–2020 sin realizar imputaciones artificiales.
* **Por qué:** En los reportes de 2018 a 2020 las empresas rurales fueron consolidadas bajo la columna `Sin georreferenciar`, comenzando su desagregación territorial explícita a partir de 2021. Documentar este cambio evita interpretar erróneamente los ceros iniciales como ausencia de actividad económica.
## Ajustes metodológicos de revisión (Diciembre 2026)

1. **Inclusión de «Sin georreferenciar» en el total municipal (2018–2022):**
   * *Hallazgo:* Entre 2018 y 2020 la base agrupa ~15.000 empresas en la columna `Sin georreferenciar` (15.080 en 2020) que en 2021 pasan a distribuirse en comunas y corregimientos (quedando solo 256 en 2021).
   * *Decisión:* Se incluyó `Sin georreferenciar` en el cálculo del total anual de Medellín (`Total_Medellin`) en SQL (`04_variacion_neta_anual.sql`), en el script (`analisis_e12.py`) y en el tablero (`app_tablero.py`) para evitar un salto ficticio en 2021 (+22.083 sin esa columna frente a la variación neta clasificada de **+7.259** empresas). Asimismo, se documenta como límite metodológico que la categoría `Sin CIIU` pasó de **3.119** empresas en 2020 a **24** en 2021; al contabilizar el total general sin exclusión de reclasificación, la variación neta de 2021 es de **+4.164** empresas. Para los rankings internos entre comunas, se mantiene la base georreferenciada.

2. **Tratamiento de crecimientos con base cero (2018 vs. 2022):**
   * *Decisión:* En `notebooks/analisis_e12.py`, cuando un sector registra `0` empresas en 2018, se eliminó la sustitución artificial `.replace(0, 1)` y se reporta explícitamente como **`No calculable`** para evitar porcentajes distorsionados.

3. **Estandarización de nombres en SQL (`04_variacion_neta_anual.sql`):**
   * *Decisión:* Se alineó la consulta con la tabla `empresas_medellin`, el nombre exacto de columna `PALMITAS` y el filtro de exclusión sobre `Descripción <> 'Sin CIIU'`.

4. **Conciliación final entre herramientas y evidencia visual (15–16 de diciembre de 2026):**
   * *Decisión:* Se unificaron los totales y porcentajes en `README.md`, `tablero/README.md` y el **Informe Ejecutivo de Looker Studio** (**110.832** empresas clasificadas = **103.999** en las 16 comunas + **5.693** en los 5 corregimientos [subtotal georreferenciado **109.692**] + **1.140** sin georreferenciar; concentración Top 3 del **52,6 %** sobre el total urbano de **103.999**). En **Power BI Desktop** (`PROYECTO ESTUDIA E-12.pbix`) se aplicaron los filtros de página `AÑO = 2022` y exclusión de `Sin CIIU`, se ajustó el formato numérico sin abreviación de miles (**110.832** y **103.999**), se eliminaron contenedores vacíos y se reexportó `PROYECTO ESTUDIA E-12.pdf`, adjuntando las capturas de ejecución en `tablero/README.md`.

## Registro de uso de Inteligencia Artificial (Requisito del curso)

* **Herramienta utilizada:** Asistente de IA conversacional (Gemini).
* **Qué se le pidió:**
  * Estructura inicial y sintaxis para las consultas SQL de agregación (`GROUP BY`, `CASE WHEN` y funciones de ventana `LAG`).
  * Apoyo en la estructura del script de limpieza en `pandas` y generación de los gráficos interactivos en `Streamlit` y `Plotly`.
  * Revisión de redacción técnica para la documentación del repositorio (`README.md`, `diccionario.md` y `bitacora.md`).
* **Qué se cambió y ajustó manualmente:**
  * Se corrigieron nombres de columnas y archivos específicos de la fuente oficial (`Estructura_empresarial_Medellín_según_comunas_y_divisiones_de_la_CIIU_20261120.xlsx`, `PALMITAS` en lugar de `SAN SEBASTIAN DE PALMITAS` y el filtro de `Sin CIIU` sobre `Descripción` en vez de `División`).
  * Se ajustó el cálculo del total municipal para sumar `Sin georreferenciar` y corregir la ruptura metodológica de 2021, y se reemplazó la división entre 1 por la etiqueta `"No calculable"`.
  * Se desactivó la traducción automática del navegador que alteraba palabras reservadas de Python al visualizar el código en GitHub.
* **Cómo se comprobó:**
  * Ejecución local del script `analisis_e12.py` y verificación cruzada de los totales por año directamente contra las sumas en Excel.
  * Ejecución y prueba visual interactiva del tablero en local (`app_tablero.py`) validando cada filtro anual y cada etiqueta de los gráficos.

### 2026-12-16 — Ajustes finales tras revisión de entrega
* **Corrección de desglose territorial 2022 y denominador:** Se unificó el total municipal de **110.832** empresas (**103.999** en las 16 comunas + **5.693** en los 5 corregimientos [subtotal georreferenciado **109.692**] + **1.140** sin georreferenciar), explicitando que el **52,6 %** de concentración del Top 3 se calcula sobre las **103.999** empresas urbanas y corrigiendo en `diccionario.md` el corte de `256` sin georreferenciar a **2021**.
* **Límite metodológico por reclasificación en 2021 («Sin CIIU»):** Se documentó en `README.md`, `bitacora.md` y el Informe Ejecutivo de Looker Studio que la categoría *«Sin CIIU»* pasó de **3.119** empresas en 2020 a **24** en 2021, acotando la variación neta total a **+4.164** frente a los **+7.259** registros clasificados.
* **Depuración de afirmaciones sectoriales:** Se retiraron las menciones sin soporte en la base sobre brechas de oferta en Robledo, Belén y Manrique y liderazgo de actividades profesionales, precisando que el **comercio al por menor** lidera con **26.626 empresas** y que el **sector cuaternario** creció todos los años, incluso en 2020 (**1.949** a **2.900**, **+48,8 %**).
* **Visualización en Streamlit:** Se agregó `st.plotly_chart(fig4, use_container_width=True)` al final del bloque del gráfico 4 en `tablero/app_tablero.py` y se actualizó el respaldo PDF en `tablero/`.
