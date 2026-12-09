
import subprocess
import sys

from pathlib import Path


# 1. Directorio principal del proyecto
BASE_DIR = Path(__file__).resolve().parent


# 2. Ejecutar modulos independientes
def ejecutar_modulo(nombre):

    ruta = BASE_DIR / nombre

    if not ruta.exists():
        print("No se encontro el modulo:", nombre)
        return

    resultado = subprocess.run(
        [sys.executable, str(ruta)],
        cwd=BASE_DIR
    )

    if resultado.returncode == 0:
        print("\nModulo ejecutado correctamente.")

    else:
        print("\nSe presento un error en la ejecucion.")


# 3. Ejecutar pruebas automatizadas
def ejecutar_pruebas():

    resultado = subprocess.run(
        [sys.executable, "-m", "pytest", "tests", "-v"],
        cwd=BASE_DIR
    )

    if resultado.returncode == 0:
        print("\nPruebas ejecutadas correctamente.")

    else:
        print("\nRevise los resultados de las pruebas.")


# 4. Mostrar menu principal
def mostrar_menu():

    print("\n==========================================")
    print("     TRANSPORTE INTELIGENTE BOGOTA")
    print("==========================================")
    print("1. Recolectar datos")
    print("2. Limpiar y preparar datos")
    print("3. Analizar datos mediante IA")
    print("4. Generar propuestas de optimizacion")
    print("5. Generar graficas estadisticas")
    print("6. Ejecutar pruebas automatizadas")
    print("7. Salir")
    print("==========================================")


# 5. Control del programa
def main():

    while True:

        mostrar_menu()

        opcion = input(
            "Seleccione una opcion: "
        ).strip()

        if opcion == "1":
            ejecutar_modulo("recoleccion.py")

        elif opcion == "2":
            ejecutar_modulo("limpieza.py")

        elif opcion == "3":
            ejecutar_modulo("analisis.py")

        elif opcion == "4":
            ejecutar_modulo("propuestas.py")

        elif opcion == "5":
            ejecutar_modulo("graficas.py")

        elif opcion == "6":
            ejecutar_pruebas()

        elif opcion == "7":
            print("\nGracias por utilizar el sistema.")
            print("Programa finalizado.")
            break

        else:
            print("\nOpcion incorrecta. Intente nuevamente.")

        input("\nPresione Enter para continuar...")


# 6. Ejecucion principal
if __name__ == "__main__":
    main()
