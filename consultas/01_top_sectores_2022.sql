-- Pregunta que responde: ¿Cuáles son los 5 sectores económicos (divisiones CIIU) con mayor número de empresas en Medellín durante el año 2022?
-- Cifra de control que devuelve: 5 filas ordenadas de mayor a menor; el sector líder (División 47 - Comercio al por menor) supera las 22.000 empresas activas.

SELECT 
    "División",
    "Descripción",
    ("POPULAR" + "SANTA CRUZ" + "MANRIQUE" + "ARANJUEZ" + "CASTILLA" + 
     "DOCE DE OCTUBRE" + "ROBLEDO" + "VILLA HERMOSA" + "BUENOS AIRES" + 
     "LA CANDELARIA" + "LAURELES-ESTADIO" + "LA AMERICA" + "SAN JAVIER" + 
     "EL POBLADO" + "GUAYABAL" + "BELEN" + "PALMITAS" + "SAN CRISTOBAL" + 
     "ALTAVISTA" + "SAN ANTONIO DE PRADO" + "SANTA ELENA") AS total_empresas_2022
FROM tejido_medellin
WHERE "AÑO" = 2022 AND LOWER("Descripción") <> 'sin ciiu'
ORDER BY total_empresas_2022 DESC
LIMIT 5;
