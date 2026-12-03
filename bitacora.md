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
