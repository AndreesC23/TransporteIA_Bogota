
import csv
import pytest

from hypothesis import given, strategies as st

import propuestas

from propuestas import (
    propose_optimizations,
    RECOMENDACIONES
)


# 1. Generacion de una propuesta
def test_generar_propuesta():

    datos = {"Orden y acceso": 5}

    resultado = propose_optimizations(datos)

    assert len(resultado) == 1
    assert resultado[0]["problematica"] == "Orden y acceso"
    assert resultado[0]["cantidad"] == 5
    assert resultado[0]["prioridad"] == "Alta"

    assert resultado[0]["propuesta"] == (
        RECOMENDACIONES["Orden y acceso"]
    )


# 2. Validacion de niveles de prioridad
@pytest.mark.parametrize(
    "cantidad, prioridad",
    [
        (1, "Baja"),
        (2, "Media"),
        (3, "Media"),
        (4, "Alta"),
        (5, "Alta")
    ]
)
def test_niveles_prioridad(cantidad, prioridad):

    datos = {"Orden y acceso": cantidad}

    resultado = propose_optimizations(datos)

    assert resultado[0]["prioridad"] == prioridad


# 3. Validacion de datos vacios
def test_propuestas_vacias():

    resultado = propose_optimizations({})

    assert resultado == []


# 4. Validacion de cantidades invalidas
def test_cantidades_invalidas():

    datos = {
        "Orden y acceso": 0,
        "Cultura ciudadana": -3
    }

    resultado = propose_optimizations(datos)

    assert resultado == []


# 5. Validacion de categorias desconocidas
def test_categoria_desconocida():

    datos = {"Categoria desconocida": 10}

    resultado = propose_optimizations(datos)

    assert resultado == []


# 6. Ordenamiento de propuestas
def test_ordenamiento_propuestas():

    datos = {
        "Cultura ciudadana": 2,
        "Orden y acceso": 5,
        "Personal de apoyo": 4
    }

    resultado = propose_optimizations(datos)

    cantidades = [
        elemento["cantidad"]
        for elemento in resultado
    ]

    assert cantidades == [5, 4, 2]


# 7. Almacenamiento de propuestas
def test_guardar_propuestas(tmp_path, monkeypatch):

    archivo = tmp_path / "propuestas.csv"

    monkeypatch.setattr(
        propuestas,
        "ARCHIVO_PROPUESTAS",
        archivo
    )

    datos = {"Orden y acceso": 5}

    resultado = propose_optimizations(datos)

    propuestas.guardar_propuestas(resultado)

    assert archivo.exists()

    with archivo.open(
        encoding="utf-8-sig", newline=""
    ) as contenido:

        registros = list(csv.DictReader(contenido))

    assert len(registros) == 1
    assert registros[0]["prioridad"] == "Alta"
    assert registros[0]["cantidad"] == "5"


# 8. Prueba con datos generados por Hypothesis
@given(
    st.dictionaries(
        keys=st.sampled_from(list(RECOMENDACIONES)),
        values=st.integers(
            min_value=-10,
            max_value=100
        )
    )
)
def test_propuestas_aleatorias(datos):

    resultado = propose_optimizations(datos)

    assert isinstance(resultado, list)

    categorias_esperadas = {
        categoria
        for categoria, cantidad in datos.items()
        if cantidad > 0
    }

    assert len(resultado) == len(categorias_esperadas)

    assert {
        elemento["problematica"]
        for elemento in resultado
    } == categorias_esperadas

    for elemento in resultado:

        assert elemento["cantidad"] > 0

        assert elemento["cantidad"] == (
            datos[elemento["problematica"]]
        )

        assert elemento["prioridad"] in [
            "Alta", "Media", "Baja"
        ]


# 9. Validacion de prioridades con Hypothesis
@given(st.integers(min_value=1, max_value=1000))
def test_prioridades_aleatorias(cantidad):

    datos = {"Orden y acceso": cantidad}

    resultado = propose_optimizations(datos)

    prioridad = resultado[0]["prioridad"]

    if cantidad >= 4:
        assert prioridad == "Alta"

    elif cantidad >= 2:
        assert prioridad == "Media"

    else:
        assert prioridad == "Baja"
