"""La lógica de calidad que no necesita embeddings."""

import numpy as np

from conftest import RAIZ, cargar_modulo

RUTA_AUDITAR = RAIZ / "02-datos" / "03-calidad-de-datos" / "auditar_calidad.py"

EJEMPLOS = [
    {"origen": "1", "categoria": "devolucion", "texto": "dev 1a"},
    {"origen": "1", "categoria": "devolucion", "texto": "dev 1b"},
    {"origen": "2", "categoria": "devolucion", "texto": "dev 2"},
    {"origen": "3", "categoria": "envio", "texto": "env 3"},
    {"origen": "4", "categoria": "garantia", "texto": "gar 4"},
    {"origen": "5", "categoria": "producto", "texto": "prod 5"},
    {"origen": "6", "categoria": "cobro", "texto": "cob 6"},
]


def modulo():
    return cargar_modulo("auditar_logica", RUTA_AUDITAR)


def test_un_origen_por_categoria_a_validacion():
    elegidos = modulo().origenes_validacion(EJEMPLOS)
    # devolucion tiene dos orígenes: el de menos ejemplos (el 2) gana.
    assert elegidos == {"2", "3", "4", "5", "6"}


def test_dividir_no_comparte_origenes():
    mod = modulo()
    entrenamiento, validacion = mod.dividir(EJEMPLOS)
    assert set(entrenamiento) | set(validacion) == set(range(len(EJEMPLOS)))
    assert not set(entrenamiento) & set(validacion)
    origenes_ent = {EJEMPLOS[i]["origen"] for i in entrenamiento}
    origenes_val = {EJEMPLOS[i]["origen"] for i in validacion}
    assert not origenes_ent & origenes_val, "Un origen no puede estar en los dos lados"
    assert all(EJEMPLOS[i]["origen"] in {"2", "3", "4", "5", "6"} for i in validacion)


def test_predecir_devuelve_la_etiqueta_del_vecino():
    mod = modulo()
    vectores = np.array([
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 0.0],  # idéntico al primero
    ])
    etiquetas = ["devolucion", "envio", "garantia"]
    reales, predichas = mod.predecir(vectores, etiquetas, [0, 1], [2])
    assert reales == ["garantia"]
    assert predichas == ["devolucion"], "El vecino más cercano es el ejemplo 0"