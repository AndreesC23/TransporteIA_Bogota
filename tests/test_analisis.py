
from hypothesis import given, strategies as st, settings

from analisis import analyze_data, normalizar


# 1. Prueba de normalizacion de texto
def test_normalizar_texto():

    resultado = normalizar("EDUCACIÓN")

    assert resultado == "educacion"


# 2. Prueba de analisis sin comentarios
def test_analisis_vacio():

    lugares, problematicas = analyze_data([])

    assert lugares == {}
    assert problematicas == {}


# 3. Identificacion de orden y acceso
def test_identificar_orden():

    datos = [
        "Es necesario mejorar el orden y las filas."
    ]

    lugares, problematicas = analyze_data(datos)

    assert problematicas["Orden y acceso"] == 1


# 4. Identificacion de multiples categorias
def test_multiples_categorias():

    datos = [
        "Existe sobrecupo y falta de cultura ciudadana."
    ]

    lugares, problematicas = analyze_data(datos)

    assert problematicas["Sobrecupo y capacidad"] == 1
    assert problematicas["Cultura ciudadana"] == 1


# 5. Evitar conteos repetidos por comentario
def test_conteo_por_comentario():

    datos = [
        "Orden, orden y mas orden en las filas."
    ]

    lugares, problematicas = analyze_data(datos)

    assert problematicas["Orden y acceso"] == 1


# 6. Prueba con textos generados por Hypothesis
@settings(max_examples=30, deadline=None)
@given(st.lists(st.text(max_size=100), max_size=10))
def test_analisis_textos_aleatorios(datos):

    lugares, problematicas = analyze_data(datos)

    assert isinstance(lugares, dict)
    assert isinstance(problematicas, dict)

    for cantidad in problematicas.values():

        assert 1 <= cantidad <= len(datos)

    for cantidad in lugares.values():

        assert 1 <= cantidad <= len(datos)


# 7. Validacion de frecuencias con Hypothesis
@settings(max_examples=20, deadline=None)
@given(st.integers(min_value=1, max_value=20))
def test_frecuencia_problematicas(cantidad):

    datos = [
        "Se necesita mejorar el orden."
    ] * cantidad

    lugares, problematicas = analyze_data(datos)

    assert problematicas["Orden y acceso"] == cantidad
