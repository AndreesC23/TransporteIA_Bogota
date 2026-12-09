
import csv
import re
from pathlib import Path


# 1. Configuracion de archivos
ARCHIVO_ORIGINAL = Path("datos/comentarios.csv")
ARCHIVO_LIMPIO = Path("datos/comentarios_limpios.csv")


# 2. Funcion de limpieza
def limpiar_comentario(texto):

    lineas = texto.strip().splitlines()

    # Identificar registros individuales
    if len(lineas) < 3:
        return None

    if not lineas[1].startswith("Por:"):
        return None

    comentario = []

    # Omitir fecha y nombre del participante
    for linea in lineas[2:]:

        linea = linea.strip()

        # Finalizar al encontrar las reacciones
        if re.fullmatch(
            r"\d+\s+reacci[oó]n(?:es)?",
            linea,
            flags=re.IGNORECASE
        ):
            break

        if linea:
            comentario.append(linea)

    texto_limpio = " ".join(comentario)

    return texto_limpio if texto_limpio else None


# 3. Procesamiento del archivo CSV
def limpiar_datos():

    datos_limpios = []
    total_original = 0

    with ARCHIVO_ORIGINAL.open(
        "r", encoding="utf-8-sig", newline=""
    ) as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:

            total_original += 1

            comentario = limpiar_comentario(
                fila["comentario"]
            )

            if comentario:
                datos_limpios.append(comentario)

    # Eliminar comentarios duplicados
    datos_limpios = list(dict.fromkeys(datos_limpios))

    # Guardar informacion depurada
    with ARCHIVO_LIMPIO.open(
        "w", encoding="utf-8-sig", newline=""
    ) as archivo:

        escritor = csv.writer(archivo)
        escritor.writerow(["id", "comentario"])

        for i, comentario in enumerate(
            datos_limpios, start=1
        ):
            escritor.writerow([i, comentario])

    # Mostrar resultados
    print("\n====================================")
    print("     LIMPIEZA DE DATOS")
    print("====================================")

    print("Registros originales:", total_original)
    print("Registros limpios:", len(datos_limpios))
    print(
        "Registros descartados:",
        total_original - len(datos_limpios)
    )

    print("\nArchivo generado:", ARCHIVO_LIMPIO)

    return datos_limpios


# 4. Ejecucion independiente
if __name__ == "__main__":
    limpiar_datos()
