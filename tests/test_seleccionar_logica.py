"""La lógica de selección que no necesita embeddings."""

import json

import numpy as np

from conftest import RAIZ, cargar_modulo

RUTA_SELECCIONAR = RAIZ / "02-datos" / "02-obtener-datos" / "seleccionar_sinteticos.py"


def test_normalizar_junta_espacios_y_baja_mayusculas():
    modulo = cargar_modulo(
        "seleccionar_logica", RUTA_SELECCIONAR
    )
    assert modulo.normalizar("  Hola   MÚND O ") == "hola múnd o"
    assert modulo.normalizar("ENVIO") == modulo.normalizar("envio")
    assert modulo.normalizar("  a  b ") == "a b"


def test_elegir_indices_empieza_por_el_texto_menos_parecido():
    modulo = cargar_modulo(
        "seleccionar_logica_indices", RUTA_SELECCIONAR
    )
    # Matriz 4x4: la fila 2 es la que menos se parece, en promedio, al resto.
    similitudes = np.array([
        [1.0, 0.9, 0.8, 0.9],
        [0.9, 1.0, 0.7, 0.8],
        [0.8, 0.7, 1.0, 0.6],
        [0.9, 0.8, 0.6, 1.0],
    ])
    elegidos = modulo.elegir_indices(similitudes, 2)
    assert len(elegidos) == 2
    assert len(set(elegidos)) == 2, "No puede repetir índice"
    assert elegidos == [2, 3], "Primero el menos parecido y luego el más lejano al elegido"


def test_cargar_usa_la_carpeta_local_y_si_no_los_generados(tmp_path, monkeypatch):
    modulo = cargar_modulo(
        "seleccionar_logica_cargar", RUTA_SELECCIONAR
    )
    monkeypatch.setattr(modulo, "AQUI", tmp_path)
    monkeypatch.setattr(modulo, "DATOS", tmp_path / "datos")

    local = tmp_path / "variantes_candidatas.jsonl"
    local.write_text(json.dumps({"id": "s1", "origen_id": "1",
                                 "categoria": "envio", "texto": "a"}) + "\n",
                     encoding="utf-8")
    assert len(modulo.cargar()) == 1

    local.unlink()
    generados = tmp_path / "datos" / "generados"
    generados.mkdir(parents=True)
    (generados / "variantes_candidatas.jsonl").write_text(
        json.dumps({"id": "s1", "origen_id": "1", "categoria": "envio", "texto": "a"})
        + "\n" + json.dumps({"id": "s2", "origen_id": "1", "categoria": "envio",
                             "texto": "b"}) + "\n",
        encoding="utf-8",
    )
    assert len(modulo.cargar()) == 2