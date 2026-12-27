"""El esqueleto de entrenamiento reproducible del módulo 03.

No importa torch ni peft: las pruebas usan un entrenamiento de mentira.
"""

import json

import pytest

from conftest import RAIZ, cargar_modulo

RUTA = RAIZ / "03-lora" / "plantillas" / "plantilla_ajuste.py"


class EntrenadorFalso:
    """Guarda donde se le dice, como el adaptador de verdad."""

    def __init__(self):
        self.destino = None

    def save_model(self, destino):
        self.destino = destino


@pytest.fixture
def modulo():
    return cargar_modulo("plantilla_ajuste", RUTA)


@pytest.fixture
def datos(tmp_path):
    ruta = tmp_path / "entrenamiento.jsonl"
    ruta.write_text(json.dumps({"prompt": [], "completion": []}) + "\n", encoding="utf-8")
    return {"train": str(ruta)}


def test_la_configuracion_sale_de_un_solo_lugar(modulo):
    ajuste = modulo.Ajuste(modelo_base="Qwen/Qwen3.5-0.8B")
    assert ajuste.como_lora() == {
        "r": 8, "lora_alpha": 16, "target_modules": "all-linear", "task_type": "CAUSAL_LM"}
    assert ajuste.como_entrenamiento()["learning_rate"] == 1e-4
    assert ajuste.como_entrenamiento()["seed"] == 42


def test_los_numeros_rotos_se_rechazan(modulo):
    for kwargs, mensaje in [({"modelo_base": ""}, "modelo_base"),
                            ({"r": 0}, "rango"),
                            ({"lote": 0}, "lote"),
                            ({"epocas": 0}, "épocas"),
                            ({"tasa": 0.0}, "tasa"),
                            ({"semilla": -1}, "semilla")]:
        with pytest.raises(ValueError, match=mensaje):
            ajuste = modulo.Ajuste(**{"modelo_base": "modelo"} | kwargs)
            ajuste.validar()


def test_sin_ficheros_de_datos_no_se_lanza(modulo, tmp_path):
    with pytest.raises(FileNotFoundError, match="Faltan ficheros de datos"):
        modulo.lanzar(
            modulo.Ajuste(modelo_base="modelo"),
            {"train": str(tmp_path / "no-existe.jsonl")}, tmp_path / "salida")


def test_lanzar_sin_entrenar_solo_escribe_la_ficha(modulo, datos, tmp_path):
    salida = modulo.lanzar(modulo.Ajuste(modelo_base="modelo"), datos, tmp_path / "salida")
    ficha = json.loads((tmp_path / "salida" / "ficha.json").read_text(encoding="utf-8"))
    assert ficha == salida
    assert ficha["modelo_base"] == "modelo"
    assert len(ficha["datos"]["train"]) == 64, "La huella es un SHA-256"
    assert ficha["entrenamiento"]["num_train_epochs"] == 1


def test_lanzar_entrena_y_guarda_el_adaptador(modulo, datos, tmp_path):
    entrenador = EntrenadorFalso()
    reloj = iter([1000.0, 1006.5])
    salida = modulo.lanzar(
        modulo.Ajuste(modelo_base="modelo", epocas=2),
        datos, tmp_path / "salida", entrenar=lambda lora, config: entrenador,
        pasos=49, hora=lambda: next(reloj))
    assert entrenador.destino == str(tmp_path / "salida")
    assert salida["entrenamiento"]["pasos"] == 49
    assert salida["minutos"] == pytest.approx(6.5)
    assert modulo.leer_ficha(tmp_path / "salida") == salida