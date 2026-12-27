"""La referencia con el modelo grande del módulo 03, con un cliente falso.

Ninguna prueba de este fichero llama a la API ni usa clave alguna.
"""

import json
from types import SimpleNamespace

import pytest

from conftest import RAIZ, cargar_modulo

RUTA = RAIZ / "03-lora" / "04-primer-ajuste" / "comparar.py"


class ClienteFalso:
    """Contesta la categoría que le pidan: no abre ninguna conexión."""

    def __init__(self, dichas):
        self.dichas = dict(dichas)
        self.llamadas = 0
        self.responses = self

    def create(self, *, model, instructions, input, reasoning):
        self.llamadas += 1
        assert model == "gpt-6-luna"
        assert "Brújula" in instructions
        return SimpleNamespace(output_text=self.dichas[input])


@pytest.fixture
def conjunto(tmp_path):
    filas = [
        {"id": "prueba-031", "origen_id": "31",
         "prompt": [{"role": "system", "content": "sistema"},
                    {"role": "user", "content": "Me han cobrado dos veces."}],
         "completion": [{"role": "assistant", "content": "cobro"}]},
        {"id": "prueba-032", "origen_id": "32",
         "prompt": [{"role": "system", "content": "sistema"},
                    {"role": "user", "content": "¿Cuándo llega mi pedido?"}],
         "completion": [{"role": "assistant", "content": "envio"}]},
        {"id": "prueba-033", "origen_id": "33",
         "prompt": [{"role": "system", "content": "sistema"},
                    {"role": "user", "content": "La mochila llegó rota."}],
         "completion": [{"role": "assistant", "content": "garantia"}]},
    ]
    carpeta = tmp_path / "02-datos" / "04-preparar-conjunto"
    carpeta.mkdir(parents=True)
    ruta = carpeta / "prueba.jsonl"
    ruta.write_text("".join(json.dumps(fila, ensure_ascii=False) + "\n" for fila in filas),
                    encoding="utf-8")
    # AQUI es la carpeta de la lección, dos niveles dentro del repositorio.
    leccion = tmp_path / "03-lora" / "04-primer-ajuste"
    leccion.mkdir(parents=True)
    return leccion


def test_cuenta_un_acierto_por_respuesta_exacta(monkeypatch, conjunto):
    modulo = cargar_modulo("comparar_primer_ajuste", RUTA)
    cliente = ClienteFalso({"Me han cobrado dos veces.": "cobro",
                            "¿Cuándo llega mi pedido?": "ENVIO",
                            "La mochila llegó rota.": "garantia"})
    monkeypatch.setattr(modulo, "AQUI", conjunto)
    monkeypatch.setattr(modulo, "OpenAI", lambda: cliente)
    monkeypatch.setattr(modulo, "load_dotenv", lambda: None)

    import sys
    monkeypatch.setattr(sys, "argv", ["comparar.py"])
    import io
    from contextlib import redirect_stdout
    salida = io.StringIO()
    with redirect_stdout(salida):
        modulo.main()
    texto = salida.getvalue()

    assert cliente.llamadas == 3
    assert "gpt-6-luna con la instrucción: 2/3" in texto, (
        "Solo cobra y garantía coinciden: envio en mayúsculas no cuenta"
    )