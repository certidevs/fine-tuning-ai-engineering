"""Práctica 2: el plan de una corrida de entrenamiento.

Antes de lanzar un entrenamiento conviene saber cuántos pasos van a ser. La
lección 01 lo contó con tres números: el lote, la acumulación de gradiente y
las épocas. Aquí lo generalizas.

Escribe `plan(ejemplos, lote, acumulacion, epocas)`, que devuelve un diccionario
con estas claves:

- `por_paso`: `lote * acumulacion`.
- `pasos_por_epoca`: los pasos de una época, redondeando hacia arriba, porque
  la última tanda suele salir corta.
- `pasos`: `pasos_por_epoca * epocas`.
- `minutos`: los minutos que tardará, con `rendimiento` ejemplos por minuto
  (parámetro opcional, 100 por defecto), redondeado a un decimal.

Valida los números y levanta `ValueError` con estos textos:

- `ejemplos` menor que 1: "sin ejemplos".
- `lote` o `acumulacion` menores que 1: "acumulacion no positiva".
- `epocas` menor que 1: "sin épocas".
- `rendimiento` menor o igual que 0: "rendimiento no positivo".

La receta está en la lección 01 del módulo, en el apartado de lotes, épocas y
pasos. Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-lora/practicas/practica_2.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_2_resuelta.py.
"""

import math


def plan(ejemplos: int, lote: int, acumulacion: int = 1, epocas: int = 1,
         rendimiento: float = 100.0) -> dict:
    """Cuántos pasos y cuántos minutos lleva una corrida."""
    raise NotImplementedError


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

    # La acumulación cambia los pasos por época, no el número de épocas.
    simple = plan(64, 4, 1, 2)
    con_acumulacion = plan(64, 4, 4, 2)
    assert con_acumulacion["pasos"] * 4 == simple["pasos"], (
        "Cuatro veces la acumulación tiene que dar cuatro veces menos pasos"
    )
    print("Práctica superada: el plan dice cuántos pasos y cuántos minutos.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
