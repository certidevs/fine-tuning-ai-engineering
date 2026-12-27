"""La pieza de significancia del módulo 05 y el informe del módulo 05.

Ninguna prueba llama a la API ni descarga modelos.
"""

import json

import pytest

from conftest import RAIZ, cargar_modulo

RUTA_SIGNIFICANCIA = RAIZ / "05-evaluacion" / "plantillas" / "significancia.py"
RUTA_EVALUAR = RAIZ / "05-evaluacion" / "04-informe-de-evaluacion" / "evaluar.py"

REALES = ["producto", "envio", "garantia", "devolucion", "cobro", "envio"]
ANTES = ["ninguna", "envio", "cobro", "devolucion", "cobro", "ninguna"]
DESPUES = ["producto", "envio", "garantia", "devolucion", "cobro", "envio"]


@pytest.fixture
def significancia():
    return cargar_modulo("significancia", RUTA_SIGNIFICANCIA)


def test_la_ventaja_es_uno_cero_o_menos_uno(significancia):
    diferencia = significancia.ventaja(REALES, ANTES, DESPUES)
    assert diferencia == [1, 0, 1, 0, 0, 1]
    assert sum(diferencia) == 3


def test_ventaja_con_listas_de_distinto_largo(significancia):
    with pytest.raises(ValueError, match="longitudes distintas"):
        significancia.ventaja(["a"], ["a"], ["a", "b"])


def test_el_remuestreo_se_repite_con_la_misma_semilla(significancia):
    diferencia = significancia.ventaja(REALES, ANTES, DESPUES)
    primera = significancia.remuestrear(diferencia, 200, semilla=7)
    segunda = significancia.remuestrear(diferencia, 200, semilla=7)
    otra = significancia.remuestrear(diferencia, 200, semilla=8)
    assert primera == segunda, "Con la misma semilla salen las mismas sumas"
    assert primera == sorted(primera), "Las sumas van ordenadas"
    assert primera != otra, "Con otra semilla cambia el muestreo"


def test_la_banda_del_noventa_y_cinco_rodea_la_ventaja(significancia):
    diferencia = significancia.ventaja(REALES, ANTES, DESPUES)
    bajo, alto = significancia.intervalo(diferencia, muestras=2_000, semilla=42)
    assert bajo <= sum(diferencia) <= alto
    assert bajo > 0, "Con tres mensajes ganados la ventaja no cruza el cero"
    veredicto, *_ = significancia.concluye(diferencia, muestras=2_000, semilla=42)
    assert veredicto == "medible"


def test_una_ventaja_de_un_solo_mensaje_es_ruido(significancia):
    diferencia = significancia.ventaja(["a", "b", "c"], ["a", "b", "x"],
                                       ["a", "b", "c"])
    veredicto, bajo, alto = significancia.concluye(diferencia, muestras=2_000)
    assert bajo <= 0 < alto, "Con un mensaje ganado la banda cruza el cero"
    assert veredicto == "ruido"


def test_sin_mensajes_o_sin_muestras_no_se_remuestrea(significancia):
    with pytest.raises(ValueError, match="sin mensajes"):
        significancia.remuestrear([], 10)
    with pytest.raises(ValueError, match="sin muestras"):
        significancia.remuestrear([1, 0], 0)


def test_el_informe_del_curso_no_se_publica_con_diez_mensajes():
    """La prueba del curso es pequeña y el informe lo dice."""
    modulo = cargar_modulo("evaluar_informe", RUTA_EVALUAR)
    datos = modulo.cargar()
    exigencias, decision = modulo.tabla_condiciones(datos)
    assert decision == "no publicar todavía"
    medido = {nombre: medida for nombre, _, medida, _ in modulo.condiciones(datos)}
    assert medido["mensajes de prueba"] == 10
    assert medido["aciertos del ajustado"] == "100 %"


def test_las_regresiones_del_curso_son_ninguna():
    modulo = cargar_modulo("evaluar_regresiones", RUTA_EVALUAR)
    assert modulo.regresiones() == []