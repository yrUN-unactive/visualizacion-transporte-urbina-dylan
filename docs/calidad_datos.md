# Informe de calidad de datos

## 1. Descripción del conjunto de datos

Archivo: operaciones-aeropuertos.csv

Total de registros: 16.290

Total de columnas originales: 4

Aeropuertos diferentes: 72

Período: enero de 2000 a noviembre de 2026.

## 2. Auditoría de calidad

| Variable | Problema detectado | Evidencia | Decisión adoptada | Justificación |
|---|---|---|---|---|
| mes_id | Año 2026 incompleto | Solo 11 meses disponibles | Excluir 2026 de comparaciones anuales | Evitar comparar períodos de distinta duración |
| mes_id | Fechas inválidas | 0 registros | Conservar valores | Todos los períodos tienen formato válido |
| aeropuerto_oaci | Valores ausentes | 0 registros | Conservar valores | No se detectaron nulos |
| internacional_domestico | Categorías codificadas | D e I | Crear tipo_operacion | Facilitar la interpretación |
| cnt_operaciones | Valores negativos | 0 registros | Conservar valores | No se detectaron cantidades negativas |
| cnt_operaciones | Valores iguales a cero | 0 registros | Conservar valores | No se detectaron ceros |

## 3. Duplicados

Se verificaron duplicados completos y duplicados
por combinación de:

- mes_id
- aeropuerto_oaci
- internacional_domestico

Resultado: 0 duplicados.

No fue necesario eliminar registros.

## 4. Cardinalidad

Se identificaron:

- 72 aeropuertos diferentes.
- 2 categorías de operación.
- Variables temporales mensuales.

La variable aeropuerto_oaci permite comparar
la actividad entre instalaciones aeroportuarias.

## 5. Decisiones de preparación

Se conservaron los registros originales.

Se crearon variables derivadas mediante Python.

Los datos transformados se almacenaron en
data/processed/.

No se modificó manualmente el archivo original.

## 6. Limitaciones

La ausencia de nulos y duplicados no garantiza
que todos los datos sean correctos.

No se verificó la exactitud de cada registro
contra fuentes externas.

La cobertura mensual general no garantiza
registros para todos los aeropuertos en cada mes.

## 7. Conclusión

El conjunto de datos presentó resultados
favorables en las comprobaciones realizadas.

Las principales decisiones consistieron en
mejorar la interpretación de variables y
controlar la comparabilidad temporal.