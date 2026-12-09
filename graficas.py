
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path


# 1. Configuracion de carpetas
CARPETA_DATOS = Path("datos")
CARPETA_RESULTADOS = Path("resultados")

CARPETA_GRAFICAS = CARPETA_RESULTADOS / "graficas"

CARPETA_GRAFICAS.mkdir(
    parents=True, exist_ok=True
)


# 2. Grafica de problematicas
def graficar_problematicas():

    datos = pd.read_csv(
        CARPETA_RESULTADOS / "problematicas.csv"
    )

    if datos.empty:
        print("No hay problematicas para graficar.")
        return

    datos = datos.sort_values(
        "cantidad", ascending=True
    )

    fig, ax = plt.subplots(figsize=(10, 6))

    barras = ax.barh(
        datos["categoria"],
        datos["cantidad"],
        color="#2471A3"
    )

    ax.bar_label(barras, padding=4)

    ax.set_title(
        "Problemáticas del transporte público",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Cantidad de comentarios")
    ax.set_ylabel("Categorías identificadas")

    ax.set_xlim(
        0, datos["cantidad"].max() + 1
    )

    ax.set_axisbelow(True)
    ax.grid(axis="x", alpha=0.2)

    fig.tight_layout()

    ruta = CARPETA_GRAFICAS / "problematicas.png"

    fig.savefig(
        ruta, dpi=300, bbox_inches="tight"
    )

    print("Grafica generada:", ruta)

    plt.show()
    plt.close(fig)


# 3. Grafica de prioridades
def graficar_prioridades():

    datos = pd.read_csv(
        CARPETA_RESULTADOS / "propuestas.csv"
    )

    prioridades = datos["prioridad"].value_counts()

    prioridades = prioridades.reindex(
        ["Alta", "Media", "Baja"],
        fill_value=0
    )

    if prioridades.sum() == 0:
        print("No hay propuestas para graficar.")
        return

    colores = {
        "Alta": "#E74C3C",
        "Media": "#F4D03F",
        "Baja": "#27AE60"
    }

    prioridades = prioridades[prioridades > 0]

    fig, ax = plt.subplots(figsize=(8, 6))

    ax.pie(
        prioridades.values,
        labels=prioridades.index,
        autopct="%1.1f%%",
        colors=[
            colores[p] for p in prioridades.index
        ],
        startangle=90,
        wedgeprops={
            "edgecolor": "white",
            "linewidth": 2
        }
    )

    ax.set_title(
        "Distribución de propuestas por prioridad",
        fontsize=14,
        fontweight="bold"
    )

    fig.tight_layout()

    ruta = CARPETA_GRAFICAS / "prioridades.png"

    fig.savefig(
        ruta, dpi=300, bbox_inches="tight"
    )

    print("Grafica generada:", ruta)

    plt.show()
    plt.close(fig)


# 4. Grafica de limpieza de datos
def graficar_limpieza():

    originales = pd.read_csv(
        CARPETA_DATOS / "comentarios.csv"
    )

    limpios = pd.read_csv(
        CARPETA_DATOS / "comentarios_limpios.csv"
    )

    total_original = len(originales)
    total_limpio = len(limpios)

    descartados = total_original - total_limpio

    categorias = [
        "Originales",
        "Conservados",
        "Descartados"
    ]

    cantidades = [
        total_original,
        total_limpio,
        descartados
    ]

    fig, ax = plt.subplots(figsize=(8, 6))

    barras = ax.bar(
        categorias,
        cantidades,
        color=[
            "#2471A3",
            "#27AE60",
            "#E67E22"
        ]
    )

    ax.bar_label(barras, padding=4)

    ax.set_title(
        "Resultados de la limpieza de datos",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_ylabel("Cantidad de registros")

    ax.set_ylim(
        0, max(cantidades) + 1
    )

    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)

    fig.tight_layout()

    ruta = CARPETA_GRAFICAS / "limpieza.png"

    fig.savefig(
        ruta, dpi=300, bbox_inches="tight"
    )

    print("Grafica generada:", ruta)

    plt.show()
    plt.close(fig)


# 5. Generar todas las graficas
def generar_graficas():

    print("\n====================================")
    print("     GRAFICAS ESTADISTICAS")
    print("====================================")

    graficar_problematicas()
    graficar_prioridades()
    graficar_limpieza()

    print("\nGraficas generadas correctamente.")


# 6. Ejecucion independiente
if __name__ == "__main__":
    generar_graficas()
