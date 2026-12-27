"""La lógica pura de los scripts ligeros del módulo 01."""

import pytest

from conftest import RAIZ, cargar_modulo

RUTA_FUNDAMENTOS = RAIZ / "01-fundamentos"


@pytest.fixture(scope="module")
def etiquetas():
    return cargar_modulo(
        "etiquetas", RUTA_FUNDAMENTOS / "02-prompt-rag-o-ajuste" / "etiquetas.py"
    )


@pytest.fixture(scope="module")
def puntuar():
    return cargar_modulo(
        "puntuar", RUTA_FUNDAMENTOS / "03-tipos-de-ajuste" / "puntuar.py"
    )


def test_normalizar_perdona_mayusculas_espacios_y_tildes(etiquetas):
    assert etiquetas.normalizar("garantía") == "garantia"
    assert etiquetas.normalizar("ENVIO\n") == "envio"
    assert etiquetas.normalizar("  envio  ") == "envio"


def test_normalizar_no_acepta_palabras_que_contienen_la_categoria(etiquetas):
    assert etiquetas.normalizar("reenvío") != etiquetas.normalizar("envio")
    assert etiquetas.normalizar("envio, quizá") != etiquetas.normalizar("envio")


def test_puntuar_es_estricta(puntuar):
    assert puntuar.puntuar("envio", "envio") == 1
    assert puntuar.puntuar("envio\n", "envio") == 1
    assert puntuar.puntuar("ENVIO", "envio") == 1
    assert puntuar.puntuar("envío", "envio") == 0
    assert puntuar.puntuar("envio, quizá", "envio") == 0


def test_puntuar_laxa_se_deja_engañar(puntuar):
    # La laxa es la trampa que enseña la lección: la prueba documenta el fallo.
    assert puntuar.puntuar_laxa("no es envio, es devolucion", "envio") == 1
    assert puntuar.puntuar("no es envio, es devolucion", "envio") == 0