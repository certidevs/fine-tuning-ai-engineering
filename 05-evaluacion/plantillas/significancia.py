"""Intervalo de confianza de la ventaja entre dos modelos, por remuestreo.

Diez mensajes de prueba dan una ventaja de dos o tres aciertos, y dos o tres
aciertos pueden ser ruido. Este fichero remuestrea la ventaja por mensaje y
dice, con una semilla fija, entre qué valores cae el 95 % de las muestras.

No importa modelos ni llama a la API: recibe dos listas de aciertos.

    from significancia import ventaja, intervalo

    diferencia = ventaja(reales, dichas_base, dichas_ajustado)
    bajo, alto = intervalo(diferencia, muestras=10_000, semilla=42)
    if bajo <= 0:
        print("La ventaja puede ser ruido: haz la prueba más grande")

Se ejecuta solo con una demo escrita a mano:

    uv run python 05-evaluacion/plantillas/significancia.py
"""

from __future__ import annotations

import random
from typing import Sequence


def ventaja(reales: Sequence[str], antes: Sequence[str], despues: Sequence[str]) -> list:
    """Por mensaje: +1 si el segundo acierta y el primero no, -1 al revés, 0 si empatan."""
    if not (len(reales) == len(antes) == len(despues)):
        raise ValueError("longitudes distintas")
    return [(d == r) - (a == r) for r, a, d in zip(reales, antes, despues)]


def remuestrear(diferencia: Sequence[int], muestras: int, semilla: int = 42) -> list:
    """Sumas de remuestreos con reemplazo, ordenadas de menor a mayor."""
    if not diferencia:
        raise ValueError("sin mensajes: la ventaja no se puede remuestrear")
    if muestras < 1:
        raise ValueError("sin muestras")
    azar = random.Random(semilla)
    return sorted(sum(azar.choices(diferencia, k=len(diferencia)))
                  for _ in range(muestras))


def intervalo(diferencia: Sequence[int], muestras: int = 10_000,
              semilla: int = 42) -> tuple:
    """La banda del 95 % de las sumas remuestreadas, (bajo, alto)."""
    sumas = remuestrear(diferencia, muestras, semilla)
    cola = max(1, len(sumas) // 40)          # el 2,5 % de cada lado
    return sumas[cola - 1], sumas[-cola]


def concluye(diferencia: Sequence[int], muestras: int = 10_000,
             semilla: int = 42) -> tuple:
    """("medible", bajo, alto) o ("ruido", bajo, alto): si la banda cruza el cero."""
    bajo, alto = intervalo(diferencia, muestras, semilla)
    return ("medible" if bajo > 0 else "ruido"), bajo, alto


DEMO = {
    "reales": ["producto", "envio", "garantia", "devolucion", "cobro", "envio"],
    "antes": ["ninguna", "envio", "cobro", "devolucion", "cobro", "ninguna"],
    "despues": ["producto", "envio", "garantia", "devolucion", "cobro", "envio"],
}


if __name__ == "__main__":
    diferencia = ventaja(DEMO["reales"], DEMO["antes"], DEMO["despues"])
    veredicto, bajo, alto = concluye(diferencia)
    print("ventaja por mensaje:", diferencia)
    print(f"ventaja medida: {sum(diferencia)} de {len(diferencia)} mensajes")
    print(f"95 % de las muestras: entre {bajo} y {alto}")
    print(f"Conclusión: {veredicto}")
    if veredicto == "ruido":
        print("La prueba es pequeña: añade mensajes antes de decidir.")