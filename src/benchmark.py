import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Cargar datos
df = pd.read_csv(
    "data/processed/top_aeropuertos.csv"
)

# Crear carpeta de salida
carpeta = Path("output/figures")
carpeta.mkdir(parents=True, exist_ok=True)

# =====================================
# GRÁFICO A: BARRAS
# =====================================

fig, ax = plt.subplots(figsize=(12, 6))

ax.barh(
    df["aeropuerto_oaci"],
    df["cnt_operaciones"],
    color="steelblue"
)

ax.invert_yaxis()

ax.set_title(
    "Top 10 aeropuertos por cantidad de operaciones"
)

ax.set_xlabel("Cantidad de operaciones")
ax.set_ylabel("Aeropuerto")

ax.grid(axis="x", alpha=0.3)

plt.tight_layout()

plt.savefig(
    carpeta / "benchmark_barras.png",
    dpi=300
)

plt.show()

# =====================================
# GRÁFICO B: CIRCULAR
# =====================================

fig, ax = plt.subplots(figsize=(10, 8))

ax.pie(
    df["cnt_operaciones"],
    labels=df["aeropuerto_oaci"],
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title(
    "Participación de los 10 aeropuertos principales"
)

plt.tight_layout()

plt.savefig(
    carpeta / "benchmark_circular.png",
    dpi=300
)

plt.show()

print("Benchmark visual guardado correctamente.")