
import csv
import spacy

from pathlib import Path
from collections import Counter


# 1. Cargar el modelo de lenguaje en español
nlp = spacy.load("es_core_news_sm")


# 2. Configuracion de archivos
ARCHIVO_DATOS = Path("datos/comentarios_limpios.csv")
CARPETA_RESULTADOS = Path("resultados")


# 3. Categorias de problematicas
CATEGORIAS = {
    "Cultura ciudadana": [
        "cultura", "respeto", "disciplina",
        "comportamiento", "educacion"
    ],
    "Orden y acceso": [
        "orden", "fila", "ingresar",
        "entrar", "salir", "desorden"
    ],
    "Sobrecupo y capacidad": [
        "sobrecupo", "capacidad",
        "aglomeracion", "congestion",
        "desborde"
    ],
    "Tiempos de espera": [
        "espera", "demora", "retraso",
        "frecuencia", "horario"
    ],
    "Personal de apoyo": [
        "personal", "empleado",
        "colaborador", "funcionario"
    ],
    "Bienestar del usuario": [
        "bienestar", "comodidad",
        "satisfaccion", "calidad"
    ]
}


# 4. Normalizar palabras
def normalizar(texto):

    texto = texto.lower()

    reemplazos = str.maketrans(
        "áéíóúü", "aeiouu"
    )

    return texto.translate(reemplazos)


# 5. Cargar comentarios
def cargar_datos():

    with ARCHIVO_DATOS.open(
        "r", encoding="utf-8-sig", newline=""
    ) as archivo:

        lector = csv.DictReader(archivo)

        return [
            fila["comentario"]
            for fila in lector
            if fila["comentario"].strip()
        ]


# 6. Analizar datos mediante spaCy
def analyze_data(data):

    lugares = Counter()
    problematicas = Counter()

    for doc in nlp.pipe(data):

        # Reconocimiento de lugares
        ubicaciones = {
            ent.text.strip()
            for ent in doc.ents
            if ent.label_ == "LOC"
        }

        lugares.update(ubicaciones)

        # Identificacion de palabras y lemas
        palabras = set()

        for token in doc:

            if token.is_alpha:
                palabras.add(
                    normalizar(token.text)
                )

                palabras.add(
                    normalizar(token.lemma_)
                )

        # Clasificacion por categorias
        for categoria, terminos in CATEGORIAS.items():

            if palabras.intersection(terminos):
                problematicas[categoria] += 1

    return dict(lugares), dict(problematicas)


# 7. Guardar resultados
def guardar_resultados(nombre, datos):

    CARPETA_RESULTADOS.mkdir(exist_ok=True)

    ruta = CARPETA_RESULTADOS / nombre

    with ruta.open(
        "w", encoding="utf-8-sig", newline=""
    ) as archivo:

        escritor = csv.writer(archivo)
        escritor.writerow(["categoria", "cantidad"])

        for categoria, cantidad in sorted(
            datos.items(),
            key=lambda elemento: elemento[1],
            reverse=True
        ):
            escritor.writerow([categoria, cantidad])

    print("Archivo generado:", ruta)


# 8. Ejecucion del analisis
if __name__ == "__main__":

    datos = cargar_datos()

    lugares, problematicas = analyze_data(datos)

    print("\n====================================")
    print(" ANALISIS DEL TRANSPORTE CON IA")
    print("====================================")

    print("Comentarios analizados:", len(datos))

    print("\nLUGARES IDENTIFICADOS:")

    for lugar, cantidad in lugares.items():
        print(f"{lugar}: {cantidad}")

    print("\nPROBLEMATICAS IDENTIFICADAS:")

    for problema, cantidad in sorted(
        problematicas.items(),
        key=lambda elemento: elemento[1],
        reverse=True
    ):
        print(f"{problema}: {cantidad}")

    print("\nALMACENAMIENTO DE RESULTADOS:")

    guardar_resultados(
        "lugares.csv", lugares
    )

    guardar_resultados(
        "problematicas.csv", problematicas
    )

    print("\nAnalisis finalizado correctamente.")
