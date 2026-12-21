# Evaluación 2 - Visualización de Datos de Transporte

## Autor

Dylan Samuel Urbina Vargas

Asignatura: Visualización de Datos

## 1. Problema

El transporte aéreo constituye una actividad relevante
para la conectividad nacional e internacional de Chile.

Este proyecto analiza datos públicos de operaciones
aéreas para identificar patrones temporales,
diferencias entre aeropuertos y distribución
de operaciones domésticas e internacionales.

### Pregunta principal

¿Qué patrones y diferencias se observan en las
operaciones aéreas registradas en Chile?

### Preguntas secundarias

1. ¿Qué aeropuertos concentran más operaciones?
2. ¿Cómo evolucionan las operaciones entre 2000 y 2025?
3. ¿Qué diferencias existen entre las operaciones
   domésticas e internacionales?

### Hipótesis exploratoria

Las operaciones aéreas podrían presentar una
distribución desigual entre aeropuertos y tipos
de operación.

Esta hipótesis se plantea antes de interpretar
los resultados y no constituye una conclusión.

## 2. Fuente de datos

Fuente: Portal de Datos Abiertos del Estado de Chile.

Catálogo:
https://datos.gob.cl/group/transporte

Dataset utilizado:
Operaciones de Aeronaves.

Archivo:
operaciones-aeropuertos.csv

Período observado:
Enero de 2000 a noviembre de 2026.

Registros:
16.290

Columnas originales:
4

Aeropuertos diferentes:
72

### Variables originales

- mes_id: período mensual en formato AAAAMM.
- aeropuerto_oaci: código OACI del aeropuerto.
- internacional_domestico: clasificación D o I.
- cnt_operaciones: cantidad de operaciones registradas.

### Unidad de observación

Cada registro corresponde a una combinación de
mes, aeropuerto y tipo de operación, con su
respectiva cantidad de operaciones.

### Limitaciones de la fuente

El dataset no proporciona directamente
información sobre pasajeros, ingresos,
costos o eficiencia aeroportuaria.

## 3. Adquisición

El archivo CSV fue descargado desde el
Portal de Datos Abiertos de Chile.

Los datos originales se almacenaron en:

data/raw/

Los archivos originales no fueron modificados.

## 4. Configuración del entorno

El proyecto utiliza Python y las siguientes librerías:

- pandas
- numpy
- matplotlib
- seaborn
- jupyter
- pyarrow

### Crear entorno virtual

python -m venv .venv

### Activar entorno en Windows PowerShell

.\.venv\Scripts\Activate.ps1

### Instalar dependencias

python -m pip install -r requirements.txt

## 5. Estructura del proyecto

evaluacion_02_transportes/

- data/
  - raw/
  - processed/
- notebooks/
- src/
- output/
  - figures/
- docs/
- README.md
- requirements.txt
- .gitignore

## 6. Perfilamiento

Se realizó una exploración inicial utilizando Pandas.

Se analizaron:

- Número de registros.
- Número de columnas.
- Tipos de datos.
- Variables categóricas.
- Variables numéricas.
- Valores ausentes.
- Duplicados.
- Cardinalidad.
- Estadísticas descriptivas.

### Resultados

Registros: 16.290

Columnas: 4

Aeropuertos: 72

Valores nulos: 0

Filas duplicadas: 0

Total de operaciones: 10.771.482

## 7. Calidad de datos

Se realizaron comprobaciones de:

- Valores ausentes.
- Registros duplicados.
- Duplicados por clave compuesta.
- Fechas inválidas.
- Operaciones negativas.
- Operaciones iguales a cero.

### Resultados

No se detectaron valores nulos.

No se encontraron duplicados.

No se identificaron fechas inválidas.

No se encontraron operaciones negativas
ni iguales a cero.

Estas comprobaciones no descartan
otros posibles problemas de calidad.

## 8. Preparación

Se creó una copia del dataset original.

Las transformaciones se realizaron
mediante Python y Pandas.

No fue necesario eliminar registros
durante la preparación inicial.

El archivo procesado se guardó en:

data/processed/operaciones_procesadas.csv

## 9. Variables derivadas

Se construyeron tres variables:

### anio

Se obtiene a partir de mes_id.

Permite realizar análisis anuales.

### mes

Se obtiene a partir de mes_id.

Permite analizar patrones mensuales.

### tipo_operacion

Se obtiene mediante la transformación:

D = Doméstico

I = Internacional

Permite interpretar las categorías
de manera más comprensible.

## 10. Dimensionalidad

Las variables se clasificaron según
su función analítica.

- mes_id: dimensión temporal.
- aeropuerto_oaci: dimensión categórica nominal.
- internacional_domestico: dimensión categórica nominal.
- cnt_operaciones: medida numérica discreta.
- anio: dimensión temporal.
- mes: dimensión temporal.
- tipo_operacion: dimensión categórica nominal.

La jerarquía temporal utilizada es:

Año > Mes

La cantidad de operaciones constituye
la principal medida del análisis.

## 11. Transformaciones analíticas

Se utilizaron operaciones de Pandas:

- groupby()
- sum()
- sort_values()
- reset_index()
- pivot_table()

Se realizaron agrupaciones por:

1. Año.
2. Aeropuerto.
3. Año y tipo de operación.
4. Aeropuerto y año.

Estas transformaciones permiten resumir
los datos y preparar las visualizaciones.

## 12. Diseño de visualizaciones

Las visualizaciones se seleccionaron
según las preguntas analíticas.

Para comparar aeropuertos se utilizaron
gráficos de barras.

Para estudiar la evolución temporal
se utilizaron gráficos de líneas.

Para analizar distribuciones se
utilizaron histogramas.

Para comparar categorías se utilizaron
gráficos segmentados.

Para estudiar varias dimensiones
se utilizó un mapa de calor.

## 13. Matplotlib

Se construyeron dos gráficos principales.

### Gráfico 1

Top 10 aeropuertos con más operaciones.

Archivo:
output/figures/top_10_aeropuertos.png

### Gráfico 2

Evolución anual de operaciones aéreas.

Archivo:
output/figures/evolucion_operaciones_anuales.png

## 14. Seaborn

Se construyeron dos visualizaciones.

### Gráfico 3

Distribución de operaciones por registro.

Archivo:
output/figures/distribucion_operaciones.png

### Gráfico 4

Evolución de operaciones domésticas
e internacionales.

Archivo:
output/figures/operaciones_domesticas_internacionales.png

## 15. Visualización multidimensional

Se construyó un mapa de calor utilizando:

- Año.
- Aeropuerto.
- Cantidad de operaciones.

El eje horizontal representa los años.

El eje vertical representa los aeropuertos.

La intensidad del color representa
la cantidad de operaciones.

Archivo:
output/figures/grafico_multidimensional.png

## 16. Benchmark visual

Se compararon dos representaciones
para analizar los diez aeropuertos
con mayor actividad.

### Alternativa A

Gráfico de barras horizontales.

### Alternativa B

Gráfico circular.

Se evaluaron:

- Claridad.
- Precisión.
- Comparabilidad.
- Densidad informativa.
- Carga cognitiva.
- Utilidad.

### Resultado

Se seleccionó el gráfico de barras
como representación más adecuada.

Permite comparar cantidades utilizando
una escala común y facilita la
identificación de diferencias.

## 17. Validación

Se seleccionaron dos visualizaciones:

1. Top 10 aeropuertos.
2. Evolución anual de operaciones.

Se revisaron:

- Propósito.
- Audiencia.
- Datos utilizados.
- Agregaciones.
- Escalas.
- Colores.
- Legibilidad.
- Posibles sesgos.
- Limitaciones.

La documentación se encuentra en:

docs/validacion_graficos.md

## 18. Hallazgos

### Hallazgo 1

El aeropuerto SCEL registra
3.161.746 operaciones.

Es el aeropuerto con mayor cantidad
acumulada dentro del dataset.

### Hallazgo 2

El año 2024 registra
531.226 operaciones.

Es el año con mayor cantidad
dentro del período analizado hasta 2025.

### Hallazgo 3

Operaciones domésticas:
9.327.789 (86,6%).

Operaciones internacionales:
1.443.693 (13,4%).

Las operaciones domésticas representan
la mayor proporción del total registrado.

La documentación se encuentra en:

docs/hallazgos.md

## 19. Limitaciones

El dataset no permite identificar
directamente las causas de los cambios.

Las cantidades de operaciones no
representan necesariamente pasajeros.

Los resultados dependen de la cobertura
y clasificación de los datos publicados.

Las agregaciones anuales pueden ocultar
variaciones mensuales.

## 20. Consideraciones éticas

Se decidió excluir 2026 de las
comparaciones anuales porque solamente
dispone de registros hasta noviembre.

Esta decisión evita comparar directamente
un año parcial con años completos.

La exclusión se declara explícitamente
para mantener la transparencia.

Documento:

docs/consideraciones_eticas.md

## 21. Conclusiones

El proyecto permitió aplicar técnicas
de adquisición, exploración, preparación,
transformación y visualización de datos.

Se identificaron diferencias entre
aeropuertos, variaciones temporales
y predominio de operaciones domésticas.

Las visualizaciones facilitaron
la interpretación de patrones relevantes.

Los resultados deben interpretarse
considerando las limitaciones del dataset.

## 22. Instrucciones de ejecución

Abrir una terminal en la carpeta raíz
del proyecto.

Crear y activar el entorno virtual.

Instalar las dependencias:

python -m pip install -r requirements.txt

Ejecutar los programas en este orden:

python src/explorar_datos.py

python src/graficos.py

python src/graficos_seaborn.py

python src/grafico_multidimensional.py

python src/benchmark.py

python src/hallazgos.py

Los gráficos generados se almacenan en:

output/figures/

Los datos procesados se almacenan en:

data/processed/

## 23. Autor

Dylan Samuel Urbina Vargas

Proyecto académico desarrollado
para la asignatura Visualización de Datos.