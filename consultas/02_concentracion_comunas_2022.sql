-- Pregunta que responde: ¿Cuántas empresas se concentran en las 3 comunas con mayor densidad empresarial de Medellín (La Candelaria, El Poblado y Laureles-Estadio) en 2022?
-- Cifra de control que devuelve: 1 fila con 3 columnas numéricas que juntas representan más del 45% del tejido empresarial urbano de la ciudad en 2022.

SELECT 
    SUM("LA CANDELARIA") AS total_la_candelaria,
    SUM("EL POBLADO") AS total_el_poblado,
    SUM("LAURELES-ESTADIO") AS total_laureles_estadio
FROM tejido_medellin
WHERE "AÑO" = 2022 AND LOWER("Descripción") <> 'sin ciiu';
