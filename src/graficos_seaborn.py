import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# Configuración
sns.set_theme(style="whitegrid")

# Carpeta para guardar gráficos
carpeta = Path("output/figures")
carpeta.mkdir(parents=True, exist_ok=True)

# Cargar datos procesados
df = pd.read_csv(
    "data/processed/operaciones_procesadas.csv"
)

# =====================================
# GRÁFICO 3: DISTRIBUCIÓN
# =====================================

fig, ax = plt.subplots(figsize=(12, 6))

sns.histplot(
    data=df,
    x="cnt_operaciones",
    bins=40,
    color="steelblue",
    ax=ax
)

ax.set_title(
    "Distribución de operaciones por registro"
)

ax.set_xlabel("Cantidad de operaciones")
ax.set_ylabel("Frecuencia de registros")

plt.tight_layout()

plt.savefig(
    carpeta / "distribucion_operaciones.png",
    dpi=300
)

plt.show()

print("Gráfico 3 guardado correctamente.")

# =====================================
# GRÁFICO 4: SEGMENTACIÓN
# =====================================

# Agrupar operaciones por año y tipo
df_tipo = (
    df.groupby(["anio", "tipo_operacion"])
    ["cnt_operaciones"]
    .sum()
    .reset_index()
)

# Excluir 2026 por ser un año incompleto
df_tipo = df_tipo[df_tipo["anio"] < 2026]

fig, ax = plt.subplots(figsize=(12, 6))

sns.lineplot(
    data=df_tipo,
    x="anio",
    y="cnt_operaciones",
    hue="tipo_operacion",
    marker="o",
    ax=ax
)

ax.set_title(
    "Evolución de operaciones domésticas e internacionales (2000-2025)"
)

ax.set_xlabel("Año")
ax.set_ylabel("Cantidad de operaciones")

ax.legend(title="Tipo de operación")

plt.tight_layout()

plt.savefig(
    carpeta / "operaciones_domesticas_internacionales.png",
    dpi=300
)

plt.show()

print("Gráfico 4 guardado correctamente.")