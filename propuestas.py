
import csv

from pathlib import Path


# 1. Configuracion de archivos
ARCHIVO_PROBLEMAS = Path(
    "resultados/problematicas.csv"
)

ARCHIVO_PROPUESTAS = Path(
    "resultados/propuestas.csv"
)


# 2. Recomendaciones por categoria
RECOMENDACIONES = {
    "Orden y acceso":
        "Organizar las filas y mejorar los procesos "
        "de ingreso y salida de los buses.",

    "Personal de apoyo":
        "Evaluar la redistribucion del personal "
        "de apoyo en estaciones de mayor demanda.",

    "Cultura ciudadana":
        "Fortalecer las campanas educativas "
        "sobre el uso adecuado del transporte publico.",

    "Bienestar del usuario":
        "Implementar estrategias para mejorar "
        "la experiencia y comodidad de los pasajeros.",

    "Sobrecupo y capacidad":
        "Evaluar la ocupacion de los buses y ajustar "
        "las frecuencias segun la demanda real.",

    "Tiempos de espera":
        "Revisar los horarios y frecuencias "
        "del servicio en las horas de mayor demanda."
}


# 3. Cargar resultados del analisis
def cargar_problematicas():

    with ARCHIVO_PROBLEMAS.open(
        "r", encoding="utf-8-sig", newline=""
    ) as archivo:

        lector = csv.DictReader(archivo)

        return {
            fila["categoria"]: int(fila["cantidad"])
            for fila in lector
        }


# 4. Generar propuestas de optimizacion
def propose_optimizations(issues):

    propuestas = []

    for categoria, cantidad in sorted(
        issues.items(),
        key=lambda elemento: elemento[1],
        reverse=True
    ):

        if cantidad <= 0:
            continue

        if categoria not in RECOMENDACIONES:
            continue

        # Prioridad exploratoria segun frecuencia
        if cantidad >= 4:
            prioridad = "Alta"

        elif cantidad >= 2:
            prioridad = "Media"

        else:
            prioridad = "Baja"

        propuestas.append({
            "problematica": categoria,
            "cantidad": cantidad,
            "prioridad": prioridad,
            "propuesta": RECOMENDACIONES[categoria]
        })

    return propuestas


# 5. Guardar las propuestas
def guardar_propuestas(propuestas):

    ARCHIVO_PROPUESTAS.parent.mkdir(
        parents=True, exist_ok=True
    )

    with ARCHIVO_PROPUESTAS.open(
        "w", encoding="utf-8-sig", newline=""
    ) as archivo:

        campos = [
            "problematica",
            "cantidad",
            "prioridad",
            "propuesta"
        ]

        escritor = csv.DictWriter(
            archivo, fieldnames=campos
        )

        escritor.writeheader()
        escritor.writerows(propuestas)

    print("\nArchivo generado:", ARCHIVO_PROPUESTAS)


# 6. Ejecucion independiente
if __name__ == "__main__":

    problemas = cargar_problematicas()

    propuestas = propose_optimizations(problemas)

    print("\n====================================")
    print("    PROPUESTAS DE OPTIMIZACION")
    print("====================================")

    print("Total de propuestas:", len(propuestas))

    for i, propuesta in enumerate(
        propuestas, start=1
    ):

        print(f"\nPROPUESTA {i}")
        print("Problematica:", propuesta["problematica"])
        print("Cantidad:", propuesta["cantidad"])
        print("Prioridad:", propuesta["prioridad"])
        print("Recomendacion:", propuesta["propuesta"])

    guardar_propuestas(propuestas)

    print("\nProceso finalizado correctamente.")
