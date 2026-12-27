"""Práctica 1: cuánto cuesta el trabajo de ajuste.

Un servicio de ajuste cobra por los tokens que procesa, con un mínimo por
trabajo. La lección 03 contó los tokens con el tokenizador del modelo; aquí se
trabaja con los números ya contados y se calcula lo que se paga.

Escribe `tokens_trabajo(por_epoca, epocas, por_evaluacion, evaluaciones)`, que
devuelve los tokens de un trabajo completo: las épocas por lo que cuesta una
época, más las evaluaciones por lo que cuesta una.

Escribe `coste(precio_por_millon, minimo_usd, tokens)`, que devuelve lo que se
paga: `tokens * precio_por_millon / 1e6`, y como poco `minimo_usd`. Redondea a
dos decimales.

Los dos levantan `ValueError` con estos textos: `sin épocas ni evaluaciones` si
las épocas y las evaluaciones son cero o negativas, `precio no negativo` si el
precio es negativo y `mínimo no negativo` si el mínimo es negativo.

La receta está en la lección 03 del módulo. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta:

    uv run python 04-gestionado/practicas/practica_1.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_1_resuelta.py.
"""


def tokens_trabajo(por_epoca: int, epocas: int, por_evaluacion: int,
                   evaluaciones: int) -> int:
    """Tokens que procesa un trabajo completo."""
    raise NotImplementedError


def coste(precio_por_millon: float, minimo_usd: float, tokens: int) -> float:
    """Lo que se paga por ese trabajo, con su mínimo."""
    raise NotImplementedError


CASOS = [
    # (por_epoca, epocas, por_evaluacion, evaluaciones), tokens
    ((26_198, 3, 2_998, 3), 87_588),
    ((1_000, 1, 500, 2), 2_000),
    ((0, 2, 0, 2), 0),
]

CASOS_COSTE = [
    # (precio, minimo, tokens), dolares
    (1.0, 4.0, 87_588, 4.0),
    (0.34, 0.0, 87_588, 0.03),
    (1.0, 2.5, 1_000_000, 2.5),
]

CASOS_MALOS = [
    ("tokens", (0, 0, 0, 0), "sin épocas ni evaluaciones"),
    ("tokens", (0, -1, 0, 0), "sin épocas ni evaluaciones"),
    ("coste", (-1.0, 0.0, 100), "precio no negativo"),
    ("coste", (1.0, -1.0, 100), "mínimo no negativo"),
]


def main():
    for (por_epoca, epocas, por_evaluacion, evaluaciones), esperado in CASOS:
        obtenido = tokens_trabajo(por_epoca, epocas, por_evaluacion, evaluaciones)
        assert obtenido == esperado, (
            f"tokens_trabajo({por_epoca}, {epocas}, {por_evaluacion}, {evaluaciones})"
            f" devolvió {obtenido} y debería devolver {esperado}"
        )

    for precio, minimo, tokens, esperado in CASOS_COSTE:
        obtenido = coste(precio, minimo, tokens)
        assert obtenido == esperado, (
            f"coste({precio}, {minimo}, {tokens}) devolvió {obtenido}"
            f" y debería devolver {esperado}"
        )

    funciones = {"tokens": tokens_trabajo, "coste": coste}
    for nombre, argumentos, mensaje in CASOS_MALOS:
        try:
            funciones[nombre](*argumentos)
        except ValueError as error:
            assert mensaje in str(error), f"Debería decir {mensaje!r} y dice {str(error)!r}"
        else:
            raise AssertionError(f"{nombre}{argumentos} no ha levantado ValueError")

    # Un trabajo grande cuesta más, y el mínimo manda cuando es pequeño.
    pequeno = coste(1.0, 4.0, tokens_trabajo(1_000, 1, 500, 1))
    grande = coste(1.0, 4.0, tokens_trabajo(1_000_000, 10, 500, 1))
    assert grande > pequeno, "Un trabajo grande cuesta más que uno pequeño"
    assert pequeno == 4.0, "Con tan pocos tokens se paga el mínimo"
    assert grande == 10.0, "Con muchos tokens manda el precio por millón"

    print("Práctica superada: el trabajo se paga por tokens, con su mínimo.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
