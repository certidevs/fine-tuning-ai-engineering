"""Práctica 3 resuelta: el grupo de trabajo y la prueba.

Las mismas funciones y comprobaciones que practica_3.py, con las funciones
hechas.

    uv run python 01-fundamentos/practicas/soluciones/practica_3_resuelta.py
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[3] / "datos"


def partes(mensajes: list[dict]) -> tuple[list[dict], list[dict]]:
    trabajo = [fila for fila in mensajes if int(fila["mensaje_id"]) <= 30]
    prueba = [fila for fila in mensajes if int(fila["mensaje_id"]) > 30]
    return trabajo, prueba


def contar_aciertos(pares: list[tuple[str, str]]) -> int:
    return sum(int(salida.strip().lower() == esperada) for esperada, salida in pares)


if __name__ == "__main__":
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