
import os
import csv

from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


# 1. Configuración de Selenium
def setup_selenium():

    os.environ["SE_SKIP_DRIVER_IN_PATH"] = "true"
    os.environ["SE_AVOID_STATS"] = "true"

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    return driver


# 2. Recolección de datos
def collect_data(driver, url):

    driver.get(url)

    try:
        publicaciones = WebDriverWait(driver, 20).until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "article")
            )
        )

        datos = [
            publicacion.text.strip()
            for publicacion in publicaciones
            if publicacion.text.strip()
        ]

        return list(dict.fromkeys(datos))

    except TimeoutException:
        print("No se encontraron publicaciones accesibles.")
        return []


# 3. Almacenamiento de datos
def save_data(datos):

    carpeta = Path("datos")
    carpeta.mkdir(exist_ok=True)

    archivo = carpeta / "comentarios.csv"

    with archivo.open(
        "w", newline="", encoding="utf-8-sig"
    ) as csvfile:

        escritor = csv.writer(csvfile)
        escritor.writerow(["comentario"])

        for comentario in datos:
            escritor.writerow([comentario])

    print("Datos guardados en:", archivo)


# 4. Ejecución del módulo
if __name__ == "__main__":

    url = (
        "https://bogota.gov.co/yo-participo/foros/cultura-en-el-uso-de-transmilenio-en-bogota"
        
    )

    driver = setup_selenium()

    try:
        datos = collect_data(driver, url)

        print("\nPublicaciones recolectadas:", len(datos))

        for i, comentario in enumerate(datos, start=1):
            print(f"\nPublicacion {i}:")
            print(comentario)

        if datos:
            save_data(datos)

    finally:
        print("\nURL actual:", driver.current_url)
        print("Titulo de la pagina:", driver.title)

        input("\nPresione Enter para cerrar el navegador...")
        driver.quit()
