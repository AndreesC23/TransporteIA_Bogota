
import csv

from unittest.mock import MagicMock, patch
from selenium.common.exceptions import TimeoutException

from recoleccion import collect_data, save_data


# 1. Prueba de recoleccion exitosa
def test_collect_data():

    driver = MagicMock()

    publicacion = MagicMock()
    publicacion.text = "Problemas de acceso en TransMilenio"

    with patch("recoleccion.WebDriverWait") as espera:

        espera.return_value.until.return_value = [
            publicacion
        ]

        datos = collect_data(
            driver, "https://example.com"
        )

    assert len(datos) == 1

    assert datos[0] == (
        "Problemas de acceso en TransMilenio"
    )


# 2. Prueba de registros duplicados
def test_datos_duplicados():

    driver = MagicMock()

    publicacion = MagicMock()
    publicacion.text = "Demoras en los buses"

    with patch("recoleccion.WebDriverWait") as espera:

        espera.return_value.until.return_value = [
            publicacion, publicacion
        ]

        datos = collect_data(
            driver, "https://example.com"
        )

    assert len(datos) == 1


# 3. Prueba de publicaciones no disponibles
def test_recoleccion_sin_resultados():

    driver = MagicMock()

    with patch("recoleccion.WebDriverWait") as espera:

        espera.return_value.until.side_effect = (
            TimeoutException()
        )

        datos = collect_data(
            driver, "https://example.com"
        )

    assert datos == []


# 4. Prueba de almacenamiento en CSV
def test_save_data(tmp_path, monkeypatch):

    monkeypatch.chdir(tmp_path)

    datos = [
        "Problemas de sobrecupo",
        "Demoras en el servicio"
    ]

    save_data(datos)

    archivo = tmp_path / "datos" / "comentarios.csv"

    assert archivo.exists()

    with archivo.open(
        encoding="utf-8-sig", newline=""
    ) as contenido:

        registros = list(csv.DictReader(contenido))

    assert len(registros) == 2

    assert registros[0]["comentario"] == datos[0]
