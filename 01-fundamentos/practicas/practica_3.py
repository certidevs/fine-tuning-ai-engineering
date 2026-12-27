"""Práctica 3: el grupo de trabajo y la prueba.

El curso entrena con los treinta primeros mensajes y guarda los diez últimos
para la comparación final. Escribe las dos funciones que hacen esa separación
y la cuenta estricta de aciertos:

- `partes(mensajes)`: recibe las filas del CSV ya leídas (una lista de
  diccionarios con `mensaje_id` y `categoria`) y devuelve una tupla con
  `(trabajo, prueba)`: trabajo lleva los ids del 1 al 30 y prueba los del 31
  al 40.
- `contar_aciertos(pares)`: recibe una lista de parejas `(esperada, salida)`
  y cuenta cuántas aciertan de forma estricta: la salida coincide con la
  categoría ignorando mayúsculas y espacios exteriores, pero no tildes ni
  texto añadido.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-fundamentos/practicas/practica_3.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_3_resuelta.py.
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"


def partes(mensajes: list[dict]) -> tuple[list[dict], list[dict]]:
    """Separa el grupo de trabajo (ids del 1 al 30) de la prueba (31 al 40)."""
    raise NotImplementedError


def contar_aciertos(pares: list[tuple[str, str]]) -> int:
    """Cuenta las parejas en las que la salida es la categoría esperada.

    Estricto: quita espacios exteriores y pasa a minúsculas, pero exige la
    categoría completa y sin tildes de más.
    """
    raise NotImplementedError


def quedan_sin_resolver():
    """Nombres de las funciones del fichero que siguen sin resolver."""
    import inspect
    import types

    return [
        nombre for nombre, objeto in list(globals().items())
        if isinstance(objeto, types.FunctionType)
        and objeto.__module__ == __name__
        and objeto is not quedan_sin_resolver
        and "NotImplementedError" in inspect.getsource(objeto)
    ]


if __name__ == "__main__":
    sin_resolver = quedan_sin_resolver()
    if sin_resolver:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: "
            + ", ".join(sin_resolver)
            + ". El enunciado está al principio del fichero y la solución,"
            " en soluciones/."
        )
        with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
            mensajes = list(csv.DictReader(fichero))

        trabajo, prueba = partes(mensajes)
        assert len(trabajo) == 30, f"El grupo de trabajo tiene {len(trabajo)} y debería 30"
        assert len(prueba) == 10, f"La prueba tiene {len(prueba)} y debería 10"
        assert [fila["mensaje_id"] for fila in prueba] == [str(n) for n in range(31, 41)], \
            "La prueba debería llevar los ids del 31 al 40, en orden"
        assert [fila["categoria"] for fila in prueba] == [
            "producto", "envio", "garantia", "devolucion", "cobro",
            "producto", "envio", "garantia", "devolucion", "cobro",
        ], "Mira las categorías reservadas"

        pares = [
            ("producto", "producto"),
            ("envio", "ENVIO"),
            ("garantia", "garantia, seguro"),
            ("devolucion", "devolucion"),
            ("cobro", "cobro"),
            ("producto", "producto "),
            ("envio", "envío"),
            ("garantia", "garantia"),
            ("devolucion", "envio"),
            ("cobro", "devolucion"),
        ]
        assert contar_aciertos(pares) == 6, "La cuenta estricta da otra cosa; mira los casos"
        assert contar_aciertos([]) == 0, "Una lista vacía no acierta nada"

        print("Práctica superada: el trabajo y la prueba están separados y la cuenta es estricta.")
