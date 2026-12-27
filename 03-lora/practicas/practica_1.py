"""Práctica 1: un paso de gradiente descendente, a mano.

La lección corrigió los pesos con una fórmula: cada peso se mueve en contra de
su gradiente, multiplicado por la tasa. Aquí lo haces con una lista de números,
que es lo que se ve en la pantalla de esa lección.

Escribe `paso(pesos, gradientes, tasa)`, que devuelve una lista nueva con los
pesos corregidos:

- Cada peso nuevo vale `peso - tasa * gradiente`.
- Los dos ficheros deben tener la misma longitud; si no, levanta `ValueError`
  con el texto "longitudes distintas".
- Una tasa negativa o cero levanta `ValueError` con "tasa no positiva".
- No modifies las listas que recibes: devuelve una nueva.

Escribe también `curva(pesos_iniciales, gradientes, tasa)`, que va aplicando el
paso una vez por tanda de gradientes y devuelve la pérdida media de cada paso
con `media(valores)`, la suma entre el número de valores. La pérdida de una
tanda es la media de `abs(peso) * abs(gradiente)` de sus pesos.

La receta está en la lección 01 del módulo: medir, calcular el gradiente y
mover el peso un poco. Rellena las funciones donde pone `raise
NotImplementedError` y ejecuta:

    uv run python 03-lora/practicas/practica_1.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_1_resuelta.py.
"""

from typing import Sequence


def media(valores: Sequence[float]) -> float:
    """Media de `valores`; con lista vacía devuelve 0.0."""
    if not valores:
        return 0.0
    return sum(valores) / len(valores)


def paso(pesos: Sequence[float], gradientes: Sequence[float], tasa: float) -> list:
    """Devuelve los pesos corregidos en contra del gradiente."""
    raise NotImplementedError


def curva(pesos_iniciales: Sequence[float], tandas, tasa: float) -> list:
    """Pérdida media antes de cada tanda de gradientes."""
    raise NotImplementedError


CASOS = [
    # pesos, gradientes, tasa, resultado esperado
    ((1.0, 2.0), (1.0, -1.0), 0.1, [0.9, 2.1]),
    ((0.5,), (-2.0,), 0.25, [1.0]),
    ((0.0, 0.0), (0.0, 0.0), 0.5, [0.0, 0.0]),
]


def main():
    for pesos, gradientes, tasa, esperado in CASOS:
        obtenido = paso(pesos, gradientes, tasa)
        assert obtenido == esperado, (
            f"paso({pesos}, {gradientes}, {tasa}) devolvió {obtenido}"
            f" y debería devolver {esperado}"
        )
    # Los de entrada se quedan intactos.
    pesos, gradientes = [1.0, 2.0], [1.0, -1.0]
    paso(pesos, gradientes, 0.1)
    assert pesos == [1.0, 2.0], "paso() ha modificado la lista de entrada"

    # Longitudes distintas y tasa no positiva, con su mensaje.
    casos_malos = [
        (([1.0, 2.0], [1.0], 0.1), "longitudes distintas"),
        (([1.0], [1.0], 0.0), "tasa no positiva"),
        (([1.0], [1.0], -0.5), "tasa no positiva"),
    ]
    for mal, mensaje in casos_malos:
        try:
            paso(*mal)
        except ValueError as error:
            assert mensaje in str(error), f"Debería decir {mensaje!r} y dice {str(error)!r}"
        else:
            raise AssertionError(f"paso{mal} no ha levantado ValueError")

    # Una tanda hace bajar la pérdida y otra la sube, según el gradiente.
    perdidas = curva([1.0, -1.0], [(1.0, 1.0), (-0.5, 0.0)], tasa=0.5)
    assert perdidas == [1.0, 0.125], f"curva() devolvió {perdidas} y debería devolver [1.0, 0.125]"
    assert curva([], [], 0.5) == [], "Sin tandas no hay pérdida que contar"

    print("Práctica superada: el peso se mueve en contra del gradiente, con su tasa.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
