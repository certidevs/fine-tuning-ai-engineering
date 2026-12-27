"""Práctica 2: reparte las cuotas.

La lección amplía cada mensaje de trabajo a varias variantes y reparte
ochenta candidatas entre las semillas de su categoría, sin dejar categorías
cortas. Escribe `cuotas(semillas_por_categoria)`: recibe un diccionario con
el número de semillas de cada categoría y devuelve otro diccionario con la
lista de cuotas de cada una, en el orden de las semillas.

La repartición es la de la lección: ochenta entre n semillas dan una base y
un resto; las primeras semillas del resto reciben una cuota más, así que
ninguna categoría se queda corta y ninguna diferencia entre semillas pasa
de uno. Si una categoría no tiene semillas, lanza `ValueError`.

Rellena la función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-datos/practicas/practica_2.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_2_resuelta.py.
"""

import csv
from collections import Counter
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"


def cuotas(semillas_por_categoria: dict[str, int]) -> dict[str, list[int]]:
    """Ochenta candidatas repartidas entre las semillas de cada categoría."""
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
        reparto = cuotas({"devolucion": 6, "envio": 7, "garantia": 1,
                          "producto": 10, "cobro": 3})
        assert reparto["garantia"] == [80], "Una sola semilla se lleva todo"
        assert reparto["producto"] == [8] * 10, "Diez semillas: ocho cada una"
        assert sum(reparto["devolucion"]) == 80, "Cada categoría suma ochenta"
        assert sum(reparto["envio"]) == 80, "Cada categoría suma ochenta"
        assert sum(reparto["cobro"]) == 80, "Cada categoría suma ochenta"
        for categoria, cantidades in reparto.items():
            assert sum(cantidades) == 80, "Cada categoría suma ochenta"
            assert max(cantidades) - min(cantidades) <= 1, "Las cuotas no quedan repartidas"
        assert reparto["devolucion"][:2] == [14, 14], "El resto va a las primeras"
        assert reparto["envio"][:3] == [12, 12, 12], "El resto va a las primeras"

        try:
            cuotas({"devolucion": 0})
        except ValueError:
            pass
        else:
            raise AssertionError("Una categoría sin semillas debería dar ValueError")

        # Con los datos reales del curso: cuenta las semillas y reparte.
        with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
            mensajes = [fila for fila in csv.DictReader(fichero)
                        if int(fila["mensaje_id"]) <= 30]
        semillas = dict(Counter(fila["categoria"] for fila in mensajes))
        assert sum(semillas.values()) == 30, "Deben ser treinta semillas"
        real = cuotas(semillas)
        for categoria, cantidad in semillas.items():
            assert len(real[categoria]) == cantidad, "Una cuota por semilla"
            assert sum(real[categoria]) == 80, "Cada categoría suma ochenta"
            assert max(real[categoria]) - min(real[categoria]) <= 1, "Reparte mejor"

        print("Práctica superada: ochenta por categoría, repartidas sin sobrantes.")
