-- ============================================================================
-- CONSULTA 04: VARIACIÓN NETA INTERANUAL DEL TEJIDO EMPRESARIAL (2018-2022)
-- Pregunta de negocio: ¿Cuál fue el saldo neto real de empresas ganadas o
-- perdidas cada año en Medellín, corrigiendo el cambio de georreferenciación
-- de 2021?
-- Nota metodológica: Se incluye "Sin georreferenciar" en el total municipal
-- porque entre 2018 y 2020 agrupaba ~15.000 unidades que en 2021 pasaron a
-- comunas y corregimientos. Sin ella, 2021 muestra un salto ficticio (+22.083)
-- frente a la variación neta real (+7.259).
-- ============================================================================

WITH totales_anuales AS (
    SELECT
        "AÑO" AS anio,
        SUM(
            "POPULAR" + "SANTA CRUZ" + "MANRIQUE" + "ARANJUEZ" +
            "CASTILLA" + "DOCE DE OCTUBRE" + "ROBLEDO" + "VILLA HERMOSA" +
            "BUENOS AIRES" + "LA CANDELARIA" + "LAURELES-ESTADIO" + "LA AMERICA" +
            "SAN JAVIER" + "EL POBLADO" + "GUAYABAL" + "BELEN" +
            "PALMITAS" + "SAN CRISTOBAL" + "ALTAVISTA" +
            "SAN ANTONIO DE PRADO" + "SANTA ELENA" +
            "Sin georreferenciar"
        ) AS total_medellin
    FROM empresas_medellin
    WHERE UPPER(TRIM("Descripción")) <> 'SIN CIIU'
    GROUP BY "AÑO"
)
SELECT
    anio,
    total_medellin,
    total_medellin - LAG(total_medellin) OVER (ORDER BY anio) AS variacion_neta_anual,
    ROUND(
        ((total_medellin - LAG(total_medellin) OVER (ORDER BY anio)) * 100.0) /
        NULLIF(LAG(total_medellin) OVER (ORDER BY anio), 0),
        2
    ) AS variacion_porcentual
FROM totales_anuales
ORDER BY anio ASC;
