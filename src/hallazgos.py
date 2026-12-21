import pandas as pd

# Cargar datos procesados
df = pd.read_csv(
    "data/processed/operaciones_procesadas.csv"
)

print("\n===== HALLAZGO 1 =====")

# Aeropuerto con más operaciones
aeropuertos = (
    df.groupby("aeropuerto_oaci")["cnt_operaciones"]
    .sum()
    .sort_values(ascending=False)
)

print("Aeropuerto con más operaciones:")
print(aeropuertos.head(1))

print("\n===== HALLAZGO 2 =====")

# Año con más operaciones
# Excluir 2026 por estar incompleto
df_completo = df[df["anio"] < 2026]

anios = (
    df_completo.groupby("anio")["cnt_operaciones"]
    .sum()
    .sort_values(ascending=False)
)

print("Año con más operaciones:")
print(anios.head(1))

print("\n===== HALLAZGO 3 =====")

# Operaciones por tipo
tipos = (
    df.groupby("tipo_operacion")["cnt_operaciones"]
    .sum()
    .sort_values(ascending=False)
)

print("Operaciones por tipo:")
print(tipos)

print("\nPORCENTAJES:")

porcentajes = (
    tipos / tipos.sum() * 100
)

print(porcentajes.round(2))