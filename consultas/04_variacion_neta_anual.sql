-- ============================================================================
-- CONSULTA 04: VARIACIÓN NETA INTERANUAL DEL TEJIDO EMPRESARIAL (2018-2022)
-- Pregunta de negocio: ¿Cuál fue el saldo neto de empresas ganadas o perdidas
-- cada año en Medellín (identificando impacto 2020 y recuperación 2021-2022)?
-- Nota metodológica: Mide variación neta de stock (Año_t - Año_t-1), ya que
-- el dataset agregado no desglosa matrículas nuevas vs. cancelaciones.
-- ============================================================================

WITH totales_anuales AS (
    SELECT
        "AÑO" AS anio,
        SUM(
            "POPULAR" + "SANTA CRUZ" + "MANRIQUE" + "ARANJUEZ" +
            "CASTILLA" + "DOCE DE OCTUBRE" + "ROBLEDO" + "VILLA HERMOSA" +
            "BUENOS AIRES" + "LA CANDELARIA" + "LAURELES-ESTADIO" + "LA AMERICA" +
            "SAN JAVIER" + "EL POBLADO" + "GUAYABAL" + "BELEN" +
            "SAN SEBASTIAN DE PALMITAS" + "SAN CRISTOBAL" + "ALTAVISTA" +
            "SAN ANTONIO DE PRADO" + "SANTA ELENA"
        ) AS total_empresas_clasificadas
    FROM estructura_empresarial_medellin
    WHERE UPPER(TRIM("División")) <> 'SIN CIIU'
    GROUP BY "AÑO"
)
SELECT
    anio,
    total_empresas_clasificadas,
    total_empresas_clasificadas - LAG(total_empresas_clasificadas) OVER (ORDER BY anio) AS variacion_neta_anual,
    ROUND(
        ((total_empresas_clasificadas - LAG(total_empresas_clasificadas) OVER (ORDER BY anio)) * 100.0) /
        NULLIF(LAG(total_empresas_clasificadas) OVER (ORDER BY anio), 0),
        2
    ) AS variacion_porcentual
FROM totales_anuales
ORDER BY anio ASC;
