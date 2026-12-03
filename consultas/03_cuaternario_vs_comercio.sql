-- Pregunta que responde: ¿Cómo ha evolucionado entre 2018 y 2022 el número de empresas del Sector Cuaternario / TI (CIIU 62, 63, 72) frente al Comercio al por menor (CIIU 47)?
-- Cifra de control que devuelve: 5 filas (una por cada año entre 2018 y 2022) comparando ambas actividades económicas.

SELECT 
    "AÑO",
    SUM(CASE WHEN "División" IN (62, 63, 72) THEN 
        ("POPULAR" + "SANTA CRUZ" + "MANRIQUE" + "ARANJUEZ" + "CASTILLA" + 
         "DOCE DE OCTUBRE" + "ROBLEDO" + "VILLA HERMOSA" + "BUENOS AIRES" + 
         "LA CANDELARIA" + "LAURELES-ESTADIO" + "LA AMERICA" + "SAN JAVIER" + 
         "EL POBLADO" + "GUAYABAL" + "BELEN") ELSE 0 END) AS empresas_sector_cuaternario,
    SUM(CASE WHEN "División" = 47 THEN 
        ("POPULAR" + "SANTA CRUZ" + "MANRIQUE" + "ARANJUEZ" + "CASTILLA" + 
         "DOCE DE OCTUBRE" + "ROBLEDO" + "VILLA HERMOSA" + "BUENOS AIRES" + 
         "LA CANDELARIA" + "LAURELES-ESTADIO" + "LA AMERICA" + "SAN JAVIER" + 
         "EL POBLADO" + "GUAYABAL" + "BELEN") ELSE 0 END) AS empresas_comercio_47
FROM tejido_medellin
GROUP BY "AÑO"
ORDER BY "AÑO";
