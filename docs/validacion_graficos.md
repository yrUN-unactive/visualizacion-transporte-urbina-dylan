# Validación de visualizaciones

## 1. Gráfico: Top 10 aeropuertos

### Propósito
Identificar los diez aeropuertos con mayor cantidad
acumulada de operaciones aéreas.

### Audiencia
Estudiantes, analistas y profesionales del transporte.

### Selección de datos
Se utilizan registros de operaciones aéreas,
agrupados por código OACI del aeropuerto.

### Agregación
Se suman las operaciones de cada aeropuerto
durante el período disponible.

### Escala
Se utiliza una escala numérica lineal para
comparar las cantidades.

### Color
Se utiliza un color uniforme para evitar
diferencias visuales innecesarias.

### Legibilidad
Las etiquetas permiten identificar los aeropuertos
mediante sus códigos OACI.

### Integridad
Las cantidades se obtienen directamente de los
datos procesados mediante agrupaciones de Pandas.

### Posibles sesgos
El gráfico muestra solamente los diez aeropuertos
con más operaciones y excluye los restantes.

### Limitaciones
No permite comparar directamente pasajeros,
capacidad aeroportuaria ni eficiencia operativa.

### Validación
Se comprueba que las barras representan las sumas
de operaciones por aeropuerto y que la escala
permite comparar sus magnitudes.

## 2. Gráfico: Evolución anual

### Propósito
Analizar cómo cambia la cantidad de operaciones
aéreas a través del tiempo.

### Audiencia
Estudiantes, investigadores y analistas del transporte.

### Selección de datos
Se utilizan las operaciones agrupadas por año.

### Agregación
Se suman las operaciones correspondientes
a cada año.

### Escala
El eje horizontal representa los años y
el vertical la cantidad de operaciones.

### Color
Se utiliza una línea azul para facilitar
la lectura de la evolución temporal.

### Legibilidad
Los puntos y las líneas permiten identificar
cambios entre períodos.

### Integridad
Los valores provienen de los registros
del dataset original.

### Posibles sesgos
La agregación anual oculta diferencias
mensuales y entre aeropuertos.

### Limitaciones
No permite explicar por sí sola las causas
de los aumentos o disminuciones observados.

### Validación
Se excluye 2026 porque los datos disponibles
solamente llegan hasta noviembre de ese año.

Esto evita comparar directamente un año
incompleto con años completos.

## Conclusión

Ambas visualizaciones cumplen propósitos distintos.

El gráfico de barras facilita la comparación
entre aeropuertos.

El gráfico de líneas permite estudiar
la evolución temporal de las operaciones.

Su interpretación debe considerar la cobertura
temporal, la agregación utilizada y las
limitaciones de los datos.

## Verificación de cobertura temporal

Se comprobó mediante Python la cantidad
de meses disponibles para cada año.

Resultados:

- Período 2000-2025: 12 meses registrados por año.
- Año 2026: 11 meses registrados.

Se confirma que 2026 es el único año
con menos de 12 meses registrados.

Por esta razón, las visualizaciones de
evolución anual consideran 2000-2025.

Esta decisión permite comparar años
con cobertura mensual equivalente.

La comprobación de cobertura no garantiza
que todos los aeropuertos tengan registros
en cada mes.