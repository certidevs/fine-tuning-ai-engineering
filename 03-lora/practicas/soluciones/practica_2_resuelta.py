"""Práctica 2 resuelta: el plan de una corrida de entrenamiento.

    uv run python 03-lora/practicas/soluciones/practica_2_resuelta.py
"""

import math


def plan(ejemplos: int, lote: int, acumulacion: int = 1, epocas: int = 1,
         rendimiento: float = 100.0) -> dict:
    """Cuántos pasos y cuántos minutos lleva una corrida."""
    if ejemplos < 1:
        raise ValueError("sin ejemplos")
    if lote < 1 or acumulacion < 1:
        raise ValueError("acumulacion no positiva")
    if epocas < 1:
        raise ValueError("sin épocas")
    if rendimiento <= 0:
        raise ValueError("rendimiento no positivo")

    por_paso = lote * acumulacion
    pasos_por_epoca = math.ceil(ejemplos / por_paso)
    pasos = pasos_por_epoca * epocas
    return {
        "por_paso": por_paso,
        "pasos_por_epoca": pasos_por_epoca,
        "pasos": pasos,
        "minutos": round(ejemplos * epocas / rendimiento, 1),
    }


CASOS = [
    # ejemplos, lote, acumulacion, epocas, rendimiento, esperado
    (390, 8, 1, 1, 100.0, {"por_paso": 8, "pasos_por_epoca": 49, "pasos": 49, "minutos": 3.9}),
    (390, 2, 4, 3, 200.0, {"por_paso": 8, "pasos_por_epoca": 49, "pasos": 147, "minutos": 5.8}),
    (16, 8, 1, 2, 16.0, {"por_paso": 8, "pasos_por_epoca": 2, "pasos": 4, "minutos": 2.0}),
    (15, 8, 1, 1, 100.0, {"por_paso": 8, "pasos_por_epoca": 2, "pasos": 2, "minutos": 0.1}),
]

CASOS_MALOS = [
    ((0, 8), "sin ejemplos"),
    ((10, 0), "acumulacion no positiva"),
    ((10, 8, 0), "acumulacion no positiva"),
    ((10, 8, 1, 0), "sin épocas"),
    ((10, 8, 1, 1, 0.0), "rendimiento no positivo"),
]


def main():
    for ejemplos, lote, acumulacion, epocas, rendimiento, esperado in CASOS:
        obtenido = plan(ejemplos, lote, acumulacion, epocas, rendimiento)
        assert obtenido == esperado, (
            f"plan({ejemplos}, {lote}, {acumulacion}, {epocas}, {rendimiento})"
            f" devolvió {obtenido} y debería devolver {esperado}"
        )

    for argumentos, mensaje in CASOS_MALOS:
        try:
            plan(*argumentos)
        except ValueError as error:
            assert mensaje in str(error), f"Debería decir {mensaje!r} y dice {str(error)!r}"
        else:
            raise AssertionError(f"plan{argumentos} no ha levantado ValueError")

    simple = plan(64, 4, 1, 2)
    con_acumulacion = plan(64, 4, 4, 2)
    assert con_acumulacion["pasos"] * 4 == simple["pasos"], (
        "Cuatro veces la acumulación tiene que dar cuatro veces menos pasos"
    )
    print("Práctica superada: el plan dice cuántos pasos y cuántos minutos.")


if __name__ == "__main__":
    main()