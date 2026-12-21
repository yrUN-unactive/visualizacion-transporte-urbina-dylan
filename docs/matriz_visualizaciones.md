# Matriz de diseño de visualizaciones

## 1. Objetivo

Relacionar las preguntas de investigación con
las variables, transformaciones y representaciones
visuales utilizadas en el proyecto.

## 2. Matriz de diseño

| Pregunta | Dimensiones | Medida | Transformación | Visualización | Justificación |
|---|---|---|---|---|---|
| P1: ¿Qué aeropuertos concentran más operaciones? | aeropuerto_oaci | cnt_operaciones | Agrupación por aeropuerto, suma y selección del Top 10 | Barras | Facilita comparar cantidades entre aeropuertos |
| P2: ¿Cómo evolucionan las operaciones entre 2000 y 2025? | anio | cnt_operaciones | Agrupación anual y suma | Líneas | Permite identificar tendencias y cambios temporales |
| P3: ¿Qué diferencias existen entre operaciones domésticas e internacionales? | anio, tipo_operacion | cnt_operaciones | Agrupación por año y tipo | Líneas segmentadas | Permite comparar ambas categorías a través del tiempo |

## 3. Visualización de distribución

Pregunta:
¿Cómo se distribuye la cantidad de operaciones
entre los registros del dataset?

Dimensión:
Intervalos de cantidad de operaciones.

Medida:
Frecuencia de registros.

Transformación:
Agrupación de valores en intervalos.

Representación:
Histograma con Seaborn.

Justificación:
Permite observar concentración, dispersión,
asimetría y posibles valores extremos.

## 4. Visualización multidimensional

Pregunta:
¿Cómo varía la cantidad de operaciones
entre aeropuertos y años?

Variables:
- anio
- aeropuerto_oaci
- cnt_operaciones

Transformación:
Tabla dinámica mediante pivot_table().

Representación:
Mapa de calor.

Canales visuales:
- Eje horizontal: año.
- Eje vertical: aeropuerto.
- Intensidad del color: cantidad de operaciones.

Justificación:
Permite comparar simultáneamente
dos dimensiones y una medida.

## 5. Carga cognitiva

Incorporar una dimensión adicional,
como el tipo de operación, aumentaría
la complejidad de la visualización.

Podría dificultar la identificación
de patrones y reducir la legibilidad.

Una alternativa sería utilizar
gráficos separados por categoría.

## 6. Conclusión

Las representaciones fueron seleccionadas
según el propósito de cada pregunta.

Los gráficos de barras permiten comparar.

Los gráficos de líneas permiten analizar
la evolución temporal.

Los histogramas permiten estudiar
distribuciones.

Los mapas de calor permiten explorar
patrones multidimensionales.