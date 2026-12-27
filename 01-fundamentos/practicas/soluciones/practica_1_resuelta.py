"""Práctica 1 resuelta: etiquetas que coinciden.

Ejecuta las mismas comprobaciones que practica_1.py, con la función hecha.

    uv run python 01-fundamentos/practicas/soluciones/practica_1_resuelta.py
"""

import sys
import unicodedata
from pathlib import Path

# La práctica y la solución comparten los casos de prueba.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import CASOS  # noqa: E402


def coincide(salida: str, esperada: str) -> bool:
    def normalizar(texto: str) -> str:
        base = unicodedata.normalize("NFD", texto.strip().casefold())
        return "".join(
            caracter for caracter in base
            if unicodedata.category(caracter) != "Mn"
        )

    return normalizar(salida) == normalizar(esperada)


if __name__ == "__main__":
    for salida, esperada, esperado in CASOS:
        obtenido = coincide(salida, esperada)
        assert obtenido == esperado, (
            f"coincide({salida!r}, {esperada!r}) devolvió {obtenido}"
            f" y debería devolver {esperado}"
        )
    print("Práctica superada: las etiquetas coinciden perdonando mayúsculas,"
          " espacios y tildes, y no acepta palabras que solo las contienen.")