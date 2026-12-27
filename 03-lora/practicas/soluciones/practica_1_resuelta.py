"""Práctica 1 resuelta: un paso de gradiente descendente, a mano.

    uv run python 03-lora/practicas/soluciones/practica_1_resuelta.py
"""

from typing import Sequence


def media(valores: Sequence[float]) -> float:
    """Media de `valores`; con lista vacía devuelve 0.0."""
    if not valores:
        return 0.0
    return sum(valores) / len(valores)


def paso(pesos: Sequence[float], gradientes: Sequence[float], tasa: float) -> list:
    """Devuelve los pesos corregidos en contra del gradiente."""
    if len(pesos) != len(gradientes):
        raise ValueError("longitudes distintas")
    if tasa <= 0:
        raise ValueError("tasa no positiva")
    return [peso - tasa * gradiente for peso, gradiente in zip(pesos, gradientes)]


def curva(pesos_iniciales: Sequence[float], tandas, tasa: float) -> list:
    """Pérdida media antes de cada tanda de gradientes."""
    pesos = list(pesos_iniciales)
    perdidas = []
    for gradientes in tandas:
        perdidas.append(media([abs(p) * abs(g) for p, g in zip(pesos, gradientes)]))
        pesos = paso(pesos, gradientes, tasa)
    return perdidas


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
    pesos, gradientes = [1.0, 2.0], [1.0, -1.0]
    paso(pesos, gradientes, 0.1)
    assert pesos == [1.0, 2.0], "paso() ha modificado la lista de entrada"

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

    perdidas = curva([1.0, -1.0], [(1.0, 1.0), (-0.5, 0.0)], tasa=0.5)
    assert perdidas == [1.0, 0.125], f"curva() devolvió {perdidas} y debería devolver [1.0, 0.125]"
    assert curva([], [], 0.5) == [], "Sin tandas no hay pérdida que contar"

    print("Práctica superada: el peso se mueve en contra del gradiente, con su tasa.")


if __name__ == "__main__":
    main()