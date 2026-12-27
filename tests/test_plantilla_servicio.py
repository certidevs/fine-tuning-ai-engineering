"""El núcleo del servicio del módulo 06.

No llama a la API ni descarga modelos.
"""

import pytest

from conftest import RAIZ, cargar_modulo

RUTA = RAIZ / "06-despliegue" / "plantillas" / "plantilla_servicio.py"


@pytest.fixture
def servicio():
    return cargar_modulo("plantilla_servicio", RUTA)


def test_la_respuesta_lleva_su_version(servicio):
    respuesta = servicio.clasificar(servicio.decir_demo,
                                    "Me han cobrado dos veces.", "ajuste-v1")
    assert respuesta == {"categoria": "cobro", "version": "ajuste-v1"}
    assert servicio.cabeceras("ajuste-v1") == {"X-Version-Modelo": "ajuste-v1"}
    assert servicio.salud("ajuste-v1") == {"estado": "ok", "version": "ajuste-v1"}


def test_lo_que_dice_el_modelo_se_limpia(servicio):
    respuesta = servicio.clasificar(lambda texto: " garantia ", "algo roto", "v1")
    assert respuesta["categoria"] == "garantia", "Los espacios de más no cuentan"


def test_sin_version_no_se_responde(servicio):
    with pytest.raises(Exception, match="sin versión"):
        servicio.clasificar(servicio.decir_demo, "algo", "")


@pytest.mark.parametrize("texto", ["", "   ", "\n"])
def test_la_entrada_vacia_se_rechaza(servicio, texto):
    with pytest.raises(servicio.EntradaInvalida, match="texto vacío"):
        servicio.validar(texto)


def test_la_entrada_larga_se_rechaza(servicio):
    with pytest.raises(servicio.EntradaInvalida, match="demasiado largo"):
        servicio.validar("x" * 2001)
    assert len(servicio.validar("x" * 2000)) == 2000


def test_una_respuesta_fuera_de_la_lista_no_se_improvisa(servicio):
    with pytest.raises(servicio.RespuestaFuera) as error:
        servicio.clasificar(lambda texto: "un poema sobre la montaña", "texto", "v1")
    assert "poema" in str(error.value)


def test_la_cifra_de_apagado(servicio):
    assert servicio.apagar(7, 20, 0.8) is True, "7 de 20 está por debajo de 0,8"
    assert servicio.apagar(16, 20, 0.8) is False
    with pytest.raises(Exception, match="sin mensajes"):
        servicio.apagar(0, 0, 0.8)
    with pytest.raises(Exception, match="entre 0 y 1"):
        servicio.apagar(1, 10, 8.0)