"""La pieza del cliente con reintentos y registro."""

from types import SimpleNamespace

import pytest

from conftest import RAIZ, cargar_modulo

RUTA_CLIENTE = RAIZ / "02-datos" / "plantillas" / "cliente_reintentos.py"


def modulo():
    return cargar_modulo("cliente_reintentos", RUTA_CLIENTE)


def test_si_puede_a_la_primera_no_espera():
    mod = modulo()
    esperas = []
    llamadas = []

    def llamada():
        llamadas.append(1)
        return "ok"

    assert mod.llamar_con_reintentos(llamada, dormir=esperas.append) == "ok"
    assert len(llamadas) == 1
    assert esperas == []


def test_reintenta_con_espera_creciente():
    mod = modulo()
    esperas = []
    llamadas = []

    def llamada():
        llamadas.append(1)
        if len(llamadas) < 3:
            raise ConnectionError("El servidor no responde")
        return "ok"

    resultado = mod.llamar_con_reintentos(
        llamada, dormir=esperas.append, espera_inicial=0.5
    )
    assert resultado == "ok"
    assert len(llamadas) == 3
    assert esperas == [0.5, 1.0]


def test_si_todo_falla_relanza_el_ultimo_error():
    mod = modulo()
    llamadas = []

    def llamada():
        llamadas.append(1)
        raise TimeoutError("sigue fallando")

    with pytest.raises(TimeoutError, match="sigue fallando"):
        mod.llamar_con_reintentos(llamada, intentos=3, dormir=lambda s: None)
    assert len(llamadas) == 3


def test_la_espera_no_pasa_del_maximo():
    mod = modulo()
    esperas = []
    llamadas = []

    def llamada():
        llamadas.append(1)
        raise ConnectionError("fallo")

    with pytest.raises(ConnectionError):
        mod.llamar_con_reintentos(
            llamada, intentos=4, espera_inicial=4.0, espera_maxima=5.0,
            dormir=esperas.append,
        )
    assert esperas == [4.0, 5.0, 5.0], "Duplica hasta el máximo y se queda ahí"


def test_el_registro_anota_los_fallos_sin_guardar_claves():
    mod = modulo()
    anotaciones = []
    registro = SimpleNamespace(
        warning=lambda mensaje, *args: anotaciones.append(("aviso", mensaje % args)),
        error=lambda mensaje, *args: anotaciones.append(("error", mensaje % args)),
    )

    def llamada():
        raise ConnectionError("caída 503")

    with pytest.raises(ConnectionError):
        mod.llamar_con_reintentos(llamada, intentos=2, dormir=lambda s: None,
                                  registro=registro)
    assert len(anotaciones) == 2
    assert anotaciones[0][0] == "aviso" and "Reintento" in anotaciones[0][1]
    assert anotaciones[1][0] == "error" and "caída 503" in anotaciones[1][1]
    unidas = " ".join(mensaje for _, mensaje in anotaciones)
    assert "sk-" not in unidas and "OPENAI" not in unidas