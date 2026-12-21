import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Cargar datos procesados
df = pd.read_csv("data/processed/top_aeropuertos.csv")

# Crear gráfico
fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(
    df["aeropuerto_oaci"],
    df["cnt_operaciones"],
    color="steelblue"
)

# Configurar gráfico
ax.set_title(
    "Top 10 aeropuertos con más operaciones en Chile",
    fontsize=14
)

ax.set_xlabel("Aeropuerto (código OACI)")
ax.set_ylabel("Cantidad total de operaciones")

plt.xticks(rotation=45)
ax.grid(axis="y", alpha=0.3)

# Ajustar diseño
plt.tight_layout()

# Guardar gráfico
carpeta = Path("output/figures")
carpeta.mkdir(parents=True, exist_ok=True)

plt.savefig(
    carpeta / "top_10_aeropuertos.png",
    dpi=300,
    bbox_inches="tight"
)

# Mostrar gráfico
plt.show()

print("Gráfico guardado correctamente.")

# PASO 10: EVOLUCIÓN ANUAL DE OPERACIONES

print("\n===== EVOLUCIÓN ANUAL =====")

# Cargar operaciones por año
df_anio = pd.read_csv(
    "data/processed/operaciones_por_anio.csv"
)

# Excluir 2026 porque está incompleto
df_anio = df_anio[df_anio["anio"] < 2026]

# Crear gráfico de líneas
fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    df_anio["anio"],
    df_anio["cnt_operaciones"],
    marker="o",
    color="darkblue",
    linewidth=2
)

# Configurar títulos y etiquetas
ax.set_title(
    "Evolución anual de operaciones aéreas en Chile (2000-2025)",
    fontsize=14
)

ax.set_xlabel("Año")
ax.set_ylabel("Cantidad total de operaciones")

# Mejorar presentación
ax.grid(True, alpha=0.3)

ax.ticklabel_format(
    style="plain",
    axis="y"
)

plt.xticks(rotation=45)

plt.tight_layout()

# Guardar gráfico
plt.savefig(
    "output/figures/evolucion_operaciones_anuales.png",
    dpi=300,
    bbox_inches="tight"
)

# Mostrar gráfico
plt.show()

print("Segundo gráfico guardado correctamente.")

