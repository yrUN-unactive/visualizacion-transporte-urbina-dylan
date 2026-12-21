import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# Cargar datos procesados
df = pd.read_csv(
    "data/processed/operaciones_procesadas.csv"
)

# Excluir 2026 porque está incompleto
df = df[df["anio"] < 2026]

# Seleccionar los 10 aeropuertos con más operaciones
top10 = (
    df.groupby("aeropuerto_oaci")["cnt_operaciones"]
    .sum()
    .nlargest(10)
    .index
)

df_top = df[df["aeropuerto_oaci"].isin(top10)]

# Agrupar operaciones por aeropuerto y año
tabla = df_top.pivot_table(
    index="aeropuerto_oaci",
    columns="anio",
    values="cnt_operaciones",
    aggfunc="sum"
)

# Crear gráfico multidimensional
fig, ax = plt.subplots(figsize=(16, 7))

sns.heatmap(
    tabla,
    cmap="Blues",
    linewidths=0.3,
    cbar_kws={"label": "Cantidad de operaciones"},
    ax=ax
)

ax.set_title(
    "Operaciones aéreas por aeropuerto y año (2000-2025)",
    fontsize=14
)

ax.set_xlabel("Año")
ax.set_ylabel("Aeropuerto (código OACI)")

plt.tight_layout()

# Guardar gráfico
carpeta = Path("output/figures")
carpeta.mkdir(parents=True, exist_ok=True)

plt.savefig(
    carpeta / "grafico_multidimensional.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Gráfico multidimensional guardado correctamente.")