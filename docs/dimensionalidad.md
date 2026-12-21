# Análisis de dimensionalidad

## 1. Objetivo

Clasificar las variables del conjunto de datos
de operaciones aéreas según su naturaleza,
cardinalidad y función analítica.

## 2. Clasificación de variables

| Variable | Tipo | Dimensión/Medida/ID | Cardinalidad | Función |
|---|---|---|---|---|
| mes_id | Temporal (AAAAMM) | Dimensión | 323 | Identificar el período |
| aeropuerto_oaci | Categórica nominal | Dimensión | 72 | Identificar aeropuertos |
| internacional_domestico | Categórica nominal | Dimensión | 2 | Clasificar operaciones |
| cnt_operaciones | Numérica discreta | Medida | 2848 | Cuantificar operaciones |
| anio | Temporal | Dimensión | 27 | Comparar años |
| mes | Temporal | Dimensión | 12 | Comparar meses |
| tipo_operacion | Categórica nominal | Dimensión | 2 | Facilitar segmentación |

## 3. Dimensiones

Las dimensiones permiten organizar los datos.

Se identificaron tres dimensiones principales:

- Temporal: año y mes.
- Aeroportuaria: código OACI.
- Tipo de operación: doméstica o internacional.

## 4. Medida

La principal medida es cnt_operaciones.

Representa la cantidad de operaciones
registradas para cada combinación de
mes, aeropuerto y tipo de operación.

Es una variable numérica discreta.

## 5. Granularidad

Cada fila representa una combinación de:

- Mes.
- Aeropuerto.
- Tipo de operación.

La cantidad de operaciones corresponde
al total registrado para esa combinación.

## 6. Jerarquía temporal

Se identificó la siguiente jerarquía:

Año > Mes

Esta jerarquía permite analizar datos
mensuales y agregarlos anualmente.

## 7. Agregación simple

Dimensión: aeropuerto_oaci.

Medida: cnt_operaciones.

Operación: suma.

Permite comparar la cantidad acumulada
de operaciones entre aeropuertos.

## 8. Agregación multidimensional

Dimensiones:

- anio.
- tipo_operacion.

Medida: cnt_operaciones.

Operación: suma.

Permite comparar la evolución anual
de las operaciones domésticas
e internacionales.

## 9. Pérdida de información

Las agregaciones simplifican los datos.

Al agrupar por año se pierde
el detalle mensual.

Al agrupar por aeropuerto se pierde
el detalle temporal y por tipo.

Por esta razón, las visualizaciones
deben declarar su nivel de agregación.

## 10. Conclusión

El análisis dimensional permitió
identificar las variables adecuadas
para comparar, segmentar y representar
las operaciones aéreas.

La medida cnt_operaciones puede
analizarse mediante distintas
dimensiones y niveles de agregación.