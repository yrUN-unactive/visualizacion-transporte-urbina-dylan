import pandas as pd
from pathlib import Path

# Buscar el archivo CSV descargado
carpeta = Path("data/raw")
archivos = list(carpeta.glob("*.csv"))

if not archivos:
    print("ERROR: No se encontró ningún archivo CSV.")
else:
    archivo = archivos[0]

    print("Archivo encontrado:", archivo.name)

    # Cargar los datos
    try:
        df = pd.read_csv(archivo, sep=None, engine="python")
    except UnicodeDecodeError:
        df = pd.read_csv(
            archivo,
            sep=None,
            engine="python",
            encoding="latin-1"
        )

    print("\nPRIMERAS 5 FILAS:")
    print(df.head())

    print("\nCANTIDAD DE FILAS Y COLUMNAS:")
    print(df.shape)

    print("\nNOMBRES DE COLUMNAS:")
    print(df.columns.tolist())

    print("\nTIPOS DE DATOS:")
    print(df.dtypes)

    print("\nVALORES NULOS:")
    print(df.isna().sum())

    print("\nFILAS DUPLICADAS:")
    print(df.duplicated().sum())

# PASO 6: ANÁLISIS DE CALIDAD

print("\n===== ANÁLISIS DE CALIDAD =====")

print("\n1. RESUMEN ESTADÍSTICO:")
print(df.describe(include="all"))

print("\n2. AEROPUERTOS DIFERENTES:")
print(df["aeropuerto_oaci"].nunique())

print("\n3. TIPOS DE OPERACIONES:")
print(df["internacional_domestico"].value_counts(dropna=False))

print("\n4. PRIMER MES REGISTRADO:")
print(df["mes_id"].min())

print("\n5. ÚLTIMO MES REGISTRADO:")
print(df["mes_id"].max())

print("\n6. TOTAL DE OPERACIONES:")
print(df["cnt_operaciones"].sum())

print("\n7. OPERACIONES NEGATIVAS:")
print((df["cnt_operaciones"] < 0).sum())

print("\n8. OPERACIONES IGUALES A CERO:")
print((df["cnt_operaciones"] == 0).sum())

print("\n9. MESES CON FORMATO INVÁLIDO:")
mes = df["mes_id"].astype(str)
fechas = pd.to_datetime(mes, format="%Y%m", errors="coerce")
print(fechas.isna().sum())

print("\n10. DUPLICADOS POR MES, AEROPUERTO Y TIPO:")
print(
    df.duplicated(
        subset=[
            "mes_id",
            "aeropuerto_oaci",
            "internacional_domestico"
        ]
    ).sum()
)

# PASO 7: PREPARACIÓN DE DATOS

print("\n===== PREPARACIÓN DE DATOS =====")

# Crear una copia para conservar los datos originales
df_limpio = df.copy()

# Crear variable año
df_limpio["anio"] = df_limpio["mes_id"] // 100

# Crear variable mes
df_limpio["mes"] = df_limpio["mes_id"] % 100

# Crear variable tipo de operación
df_limpio["tipo_operacion"] = df_limpio[
    "internacional_domestico"
].map({
    "D": "Doméstico",
    "I": "Internacional"
})

# Verificar variables nuevas
print("\nPRIMERAS 5 FILAS:")
print(df_limpio.head())

print("\nCOLUMNAS DISPONIBLES:")
print(df_limpio.columns.tolist())

# Verificar categorías sin clasificar
print("\nTIPOS SIN CLASIFICAR:")
print(df_limpio["tipo_operacion"].isna().sum())

# Guardar dataset procesado
df_limpio.to_csv(
    "data/processed/operaciones_procesadas.csv",
    index=False
)

print("\nArchivo procesado guardado correctamente.")

# PASO 8: AGRUPACIÓN DE DATOS

print("\n===== ANÁLISIS DE OPERACIONES =====")

# 1. Operaciones por año
operaciones_anio = (
    df_limpio.groupby("anio")["cnt_operaciones"]
    .sum()
    .reset_index()
)

print("\nOPERACIONES POR AÑO:")
print(operaciones_anio)

# 2. Los 10 aeropuertos con más operaciones
top_aeropuertos = (
    df_limpio.groupby("aeropuerto_oaci")["cnt_operaciones"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

print("\nTOP 10 AEROPUERTOS:")
print(top_aeropuertos)

# 3. Operaciones por año y tipo
operaciones_tipo = (
    df_limpio.groupby(
        ["anio", "tipo_operacion"]
    )["cnt_operaciones"]
    .sum()
    .reset_index()
)

print("\nOPERACIONES POR AÑO Y TIPO:")
print(operaciones_tipo)

# Guardar resultados
operaciones_anio.to_csv(
    "data/processed/operaciones_por_anio.csv",
    index=False
)

top_aeropuertos.to_csv(
    "data/processed/top_aeropuertos.csv",
    index=False
)

operaciones_tipo.to_csv(
    "data/processed/operaciones_por_tipo.csv",
    index=False
)

print("\nAgrupaciones guardadas correctamente.")

