"""El contrato del servicio del módulo 06 y los CSV de las bicicletas.

No llama a la API ni descarga modelos.
"""

import csv
import json

import pytest
from pydantic import ValidationError

from conftest import RAIZ, cargar_modulo

RUTA_CONTRATO = RAIZ / "06-despliegue" / "06-lista-de-comprobacion" / "contrato.py"
BICIS = RAIZ / "06-despliegue" / "05-mantenimiento" / "bicis.csv"
BICIS_PRUEBA = RAIZ / "06-despliegue" / "05-mantenimiento" / "bicis-prueba.csv"
CATEGORIAS = {"devolucion", "envio", "garantia", "producto", "cobro"}


def test_el_limite_sale_del_fichero_de_produccion():
    modulo = cargar_modulo("contrato_pruebas", RUTA_CONTRATO)
    produccion = json.loads((RUTA_CONTRATO.parent / "produccion.json")
                            .read_text(encoding="utf-8"))
    assert modulo.MAXIMO == produccion["maximo_caracteres"]
    aceptada = modulo.Peticion(texto="Me han cobrado dos veces.")
    assert aceptada.texto == "Me han cobrado dos veces."


def test_el_contrato_rechaza_lo_que_no_toca():
    modulo = cargar_modulo("contrato_rechaza", RUTA_CONTRATO)
    with pytest.raises(ValidationError):
        modulo.Peticion(texto="")
    with pytest.raises(ValidationError):
        modulo.Peticion(texto="x" * (modulo.MAXIMO + 1))


@pytest.mark.parametrize("ruta, minimo", [(BICIS, 30), (BICIS_PRUEBA, 10)])
def test_los_mensajes_de_bicis_estan_bien(ruta, minimo):
    with open(ruta, encoding="utf-8", newline="") as fichero:
        filas = list(csv.DictReader(fichero))
    assert len(filas) == minimo, f"{ruta.name} debería tener {minimo} mensajes"
    assert list(filas[0]) == ["categoria", "mensaje"]
    for fila in filas:
        assert fila["categoria"] in CATEGORIAS, fila
        assert fila["mensaje"].strip(), fila


def test_los_mensajes_de_prueba_no_se_repiten_con_los_de_entrenar():
    """Los diez de bicis-prueba son otros mensajes, no una copia."""
    def mensajes(ruta):
        with open(ruta, encoding="utf-8", newline="") as fichero:
            return [fila["mensaje"] for fila in csv.DictReader(fichero)]

    comunes = set(mensajes(BICIS)) & set(mensajes(BICIS_PRUEBA))
    assert not comunes, f"Se repiten mensajes: {sorted(comunes)}"