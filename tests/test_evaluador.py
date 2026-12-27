"""La pieza del evaluador con su informe."""

import json

from conftest import RAIZ, cargar_modulo

RUTA_EVALUADOR = RAIZ / "01-fundamentos" / "plantillas" / "evaluador.py"

PREDICCIONES = [
    {"esperada": "devolucion", "salida": "devolucion"},
    {"esperada": "envio", "salida": "ENVÍO"},
    {"esperada": "garantia", "salida": "garantia, seguro"},
    {"esperada": "producto", "salida": " producto "},
    {"esperada": "cobro", "salida": "devolucion"},
]


def test_evaluar_cuenta_exactos_perdonando_la_escritura():
    modulo = cargar_modulo("evaluador", RUTA_EVALUADOR)
    resultado = modulo.evaluar(PREDICCIONES)
    assert resultado["total"] == 5
    assert resultado["aciertos"] == 3, "Exacta, ENVÍO y producto pasan; la demás no"
    assert resultado["acierto"] == 0.6
    por_categoria = resultado["por_categoria"]
    assert por_categoria["envio"]["aciertos"] == 1
    assert por_categoria["garantia"]["aciertos"] == 0
    assert por_categoria["cobro"]["acierto"] == 0.0


def test_evaluar_sin_predicciones_no_divide_entre_cero():
    modulo = cargar_modulo("evaluador_vacio", RUTA_EVALUADOR)
    resultado = modulo.evaluar([])
    assert resultado == {"total": 0, "aciertos": 0, "acierto": 0.0, "por_categoria": {}}


def test_escribir_informe_deja_markdown_y_json(tmp_path):
    modulo = cargar_modulo("evaluador_informe", RUTA_EVALUADOR)
    resultado = modulo.evaluar(PREDICCIONES)
    ruta_md = tmp_path / "informe_evaluacion.md"
    ruta_json = tmp_path / "informe_evaluacion.json"
    modulo.escribir_informe(resultado, ruta_md, ruta_json)

    texto = ruta_md.read_text(encoding="utf-8")
    assert "# Informe de evaluación" in texto
    assert "| envio | 1 | 1 | 1.000 |" in texto
    assert "| garantia | 0 | 1 | 0.000 |" in texto

    guardado = json.loads(ruta_json.read_text(encoding="utf-8"))
    assert guardado["aciertos"] == 3
    assert guardado["total"] == 5