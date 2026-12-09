
from hypothesis import given, strategies as st

from limpieza import limpiar_comentario


# 1. Prueba de limpieza de un comentario valido
def test_comentario_valido():

    texto = (
        "15-ENE-2020\n"
        "Por: Usuario de prueba\n"
        "Se necesita organizar las filas.\n"
        "2 reacciones"
    )

    resultado = limpiar_comentario(texto)

    assert resultado == (
        "Se necesita organizar las filas."
    )


# 2. Prueba de comentario vacio
def test_comentario_vacio():

    resultado = limpiar_comentario("")

    assert resultado is None


# 3. Prueba de informacion general del portal
def test_informacion_no_relevante():

    texto = (
        "Portal de Bogota\n"
        "Foro de participacion\n"
        "Listado de localidades"
    )

    resultado = limpiar_comentario(texto)

    assert resultado is None


# 4. Prueba de comentarios con varias lineas
def test_comentario_multilinea():

    texto = (
        "15-ENE-2020\n"
        "Por: Usuario de prueba\n"
        "Problemas en las estaciones.\n"
        "Se necesita mayor organizacion.\n"
        "3 reacciones"
    )

    resultado = limpiar_comentario(texto)

    assert resultado == (
        "Problemas en las estaciones. "
        "Se necesita mayor organizacion."
    )


# 5. Prueba automatizada con Hypothesis
@given(st.text(max_size=500))
def test_limpieza_textos_aleatorios(texto):

    resultado = limpiar_comentario(texto)

    assert resultado is None or isinstance(
        resultado, str
    )

    if resultado is not None:
        assert resultado.strip() != ""


# 6. Validacion de contadores de reacciones
@given(st.integers(min_value=0, max_value=10000))
def test_eliminar_reacciones(cantidad):

    texto = (
        "15-ENE-2020\n"
        "Por: Usuario de prueba\n"
        "Mejorar el servicio de transporte.\n"
        f"{cantidad} reacciones"
    )

    resultado = limpiar_comentario(texto)

    assert resultado == (
        "Mejorar el servicio de transporte."
    )
