"""El generador de sintéticos, con un cliente falso de respuestas a mano.

Ninguna prueba de este fichero llama a la API ni usa clave alguna.
"""

import json
import re
import sys
from collections import Counter
from types import SimpleNamespace

import pytest

from conftest import RAIZ, cargar_modulo

RUTA_GENERAR = RAIZ / "02-datos" / "02-obtener-datos" / "generar_sinteticos.py"
CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")


class ClienteFalso:
    """Respuestas escritas a mano: no abre ninguna conexión."""

    def __init__(self):
        self.llamadas = 0
        self.responses = self

    def create(self, *, model, input, text, max_output_tokens):
        self.llamadas += 1
        instruccion = input[0]["content"]
        semilla = input[1]["content"]
        cantidad = int(re.search(r"exactamente (\d+)", instruccion).group(1))
        ejemplos = [
            {"texto": f"{semilla.rstrip('.')} (variación {i + 1})"}
            for i in range(cantidad)
        ]
        return SimpleNamespace(
            status="completed",
            output_text=json.dumps({"ejemplos": ejemplos}, ensure_ascii=False),
            usage=SimpleNamespace(input_tokens=100, output_tokens=50),
        )


@pytest.fixture
def modulo(tmp_path, monkeypatch):
    modulo = cargar_modulo("generar_sinteticos", RUTA_GENERAR)
    monkeypatch.setattr(modulo, "AQUI", tmp_path)
    return modulo


def test_limpia_los_numeros_de_pedido(modulo):
    assert modulo.limpiar("El pedido 56128 llegó tarde") == "El pedido llegó tarde"
    assert modulo.limpiar("Pedido es 1234") == "Pedido"
    assert modulo.limpiar("mi pedido#999") == "mi pedido"
    assert modulo.limpiar("Sin pedido") == "Sin pedido"


def test_la_tanda_completa_con_cliente_falso(modulo, tmp_path, monkeypatch, capsys):
    cliente = ClienteFalso()
    monkeypatch.setattr(modulo, "OpenAI", lambda: cliente)
    monkeypatch.setattr(sys, "argv", ["generar_sinteticos.py"])
    modulo.main()
    out = capsys.readouterr().out

    assert cliente.llamadas == 30, "Una llamada por semilla de trabajo"
    assert "Candidatas: 400" in out

    lineas = (tmp_path / "variantes_candidatas.jsonl").read_text(
        encoding="utf-8"
    ).splitlines()
    candidatas = [json.loads(linea) for linea in lineas]
    assert len(candidatas) == 400
    recuento = Counter(fila["categoria"] for fila in candidatas)
    assert {categoria: recuento[categoria] for categoria in CATEGORIAS} == {
        categoria: 80 for categoria in CATEGORIAS
    }
    for fila in candidatas:
        assert fila["origen_id"].isdigit() and 1 <= int(fila["origen_id"]) <= 30

    revision = json.loads((tmp_path / "revision_muestra.json").read_text(encoding="utf-8"))
    assert revision["tamano"] == 20
    assert len(revision["items"]) == 20
    assert revision["revision_humana"] is False

    medicion = json.loads((tmp_path / "medicion_generacion.json").read_text(encoding="utf-8"))
    esperado_usd = 30 * 100 * 0.10 / 1_000_000 + 30 * 50 * 0.50 / 1_000_000
    assert medicion["usd"] == pytest.approx(esperado_usd)
    assert medicion["total"] == 400


def test_el_resumen_le_la_medicion_guardada(modulo, tmp_path, monkeypatch, capsys):
    cliente = ClienteFalso()
    monkeypatch.setattr(modulo, "OpenAI", lambda: cliente)
    monkeypatch.setattr(sys, "argv", ["generar_sinteticos.py"])
    modulo.main()
    capsys.readouterr()

    monkeypatch.setattr(sys, "argv", ["generar_sinteticos.py", "--resumen"])
    modulo.main()
    out = capsys.readouterr().out
    assert "Candidatas: 400" in out
    assert "Coste estimado:" in out
    assert cliente.llamadas == 30, "El resumen no vuelve a llamar a nadie"