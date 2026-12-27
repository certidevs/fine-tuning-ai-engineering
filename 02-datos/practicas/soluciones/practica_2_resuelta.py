"""Práctica 2 resuelta: reparte las cuotas.

Las mismas funciones y comprobaciones que practica_2.py, con la función hecha.

    uv run python 02-datos/practicas/soluciones/practica_2_resuelta.py
"""

import csv
from collections import Counter
from pathlib import Path

DATOS = Path(__file__).resolve().parents[3] / "datos"


def cuotas(semillas_por_categoria: dict[str, int]) -> dict[str, list[int]]:
    if not semillas_por_categoria:
        raise ValueError("El diccionario de semillas está vacío")
    reparto = {}
    for categoria, semillas in semillas_por_categoria.items():
        if semillas <= 0:
            raise ValueError(f"La categoría {categoria} no tiene semillas")
        base, resto = divmod(80, semillas)
        reparto[categoria] = [base + (indice < resto) for indice in range(semillas)]
    return reparto


if __name__ == "__main__":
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