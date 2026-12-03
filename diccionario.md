# Diccionario de datos

Explica cada columna de tu muestra para que otra persona la entienda sin preguntarte. Si no sabes algo, escribe PENDIENTE: y qué te falta confirmar.

* **Archivo:** `datos/Estructura_empresarial_Medellín_según_comunas_y_divisiones_de_la_CIIU_20261120.xlsx`
* **Fuente y fecha de descarga:** Cámara de Comercio de Medellín para Antioquia / Datos Abiertos Medellín (2018–2022).
* **Cada fila es:** El conteo total de empresas activas de una división económica (CIIU) en un año específico, desagregado por cada comuna y corregimiento de Medellín.
* **Filas en la muestra:** 420 registros (84 divisiones CIIU por cada uno de los 5 años reportados: 2018 a 2022).
* **Campo que identifica cada fila (clave):** Combinación compuesta por `AÑO` + `División` (CIIU).

## Columnas

### `AÑO`
* **Qué significa:** Año calendario del reporte de estructura empresarial.
* **Tipo:** Número entero (2018 a 2022).
* **Valores posibles o ejemplo:** `2018`, `2019`, `2020`, `2021`, `2022`.

### `División`
* **Qué significa:** Código numérico de dos dígitos de la Clasificación Industrial Internacional Uniforme (CIIU Rev. 4 A.C.) que agrupa la actividad económica principal.
* **Tipo:** Número entero (o `999` / código especial para registros sin clasificar).
* **Valores posibles o ejemplo:** `47` (Comercio al por menor), `62` (Desarrollo de sistemas informáticos), `56` (Actividades de servicios de comidas y bebidas).

### `Descripción`
* **Qué significa:** Nombre oficial de la división económica correspondiente al código CIIU.
* **Tipo:** Texto.
* **Valores posibles o ejemplo:** `Comercio al por menor`, `Actividades de arquitectura e ingeniería`, `Sin CIIU` (aparece como `Sin Ciiu` en 2021).

### `POPULAR` ... `BELEN` (16 columnas de comunas urbanas)
* **Qué significa:** Cantidad total de empresas matriculadas o renovadas ubicadas en cada una de las 16 comunas urbanas de Medellín (`POPULAR`, `SANTA CRUZ`, `MANRIQUE`, `ARANJUEZ`, `CASTILLA`, `DOCE DE OCTUBRE`, `ROBLEDO`, `VILLA HERMOSA`, `BUENOS AIRES`, `LA CANDELARIA`, `LAURELES-ESTADIO`, `LA AMERICA`, `SAN JAVIER`, `EL POBLADO`, `GUAYABAL`, `BELEN`).
* **Tipo:** Número entero mayor o igual a 0.
* **Valores posibles o ejemplo:** `0`, `145`, `4320`.

### `PALMITAS` ... `SANTA ELENA` (5 columnas de corregimientos)
* **Qué significa:** Cantidad total de empresas ubicadas en los 5 corregimientos rurales de Medellín (`PALMITAS`, `SAN CRISTOBAL`, `ALTAVISTA`, `SAN ANTONIO DE PRADO`, `SANTA ELENA`).
* **Tipo:** Número entero mayor o igual a 0.
* **Valores posibles o ejemplo:** `0` entre 2018 y 2020 (estaban consolidados en `Sin georreferenciar`); valores desagregados a partir de `2021` y `2022`.

### `Sin georreferenciar`
* **Qué significa:** Total de empresas activas cuya dirección comercial no pudo asociarse a una comuna o corregimiento específico en el sistema de información geográfica.
* **Tipo:** Número entero mayor o igual a 0.
* **Valores posibles o ejemplo:** `85`, `412`.
Usa el código con precaución.
3. Haz clic en el botón verde Confirma los cambios... arriba a la derecha, escribe Completa diccionario de datos con todas las columnas de la muestra y confirma.
En cuanto lo guardes, haz clic en bitácora.md en el menú de la izquierda para llenarlo igual de rápido con su plantilla oficial. Avísame cuando estés ahí.
Hacer una pregunta
                        
