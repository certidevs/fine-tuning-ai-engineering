"""Práctica 1 resuelta: cuánto cuesta el trabajo de ajuste.

    uv run python 04-gestionado/practicas/soluciones/practica_1_resuelta.py
"""


def tokens_trabajo(por_epoca: int, epocas: int, por_evaluacion: int,
                   evaluaciones: int) -> int:
    """Tokens que procesa un trabajo completo."""
    if epocas < 0 or evaluaciones < 0 or (epocas == 0 and evaluaciones == 0):
        raise ValueError("sin épocas ni evaluaciones")
    return por_epoca * epocas + por_evaluacion * evaluaciones


def coste(precio_por_millon: float, minimo_usd: float, tokens: int) -> float:
    """Lo que se paga por ese trabajo, con su mínimo."""
    if precio_por_millon < 0:
        raise ValueError("precio no negativo")
    if minimo_usd < 0:
        raise ValueError("mínimo no negativo")
    return round(max(minimo_usd, tokens * precio_por_millon / 1e6), 2)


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

    pequeno = coste(1.0, 4.0, tokens_trabajo(1_000, 1, 500, 1))
    grande = coste(1.0, 4.0, tokens_trabajo(1_000_000, 10, 500, 1))
    assert grande > pequeno, "Un trabajo grande cuesta más que uno pequeño"
    assert pequeno == 4.0, "Con tan pocos tokens se paga el mínimo"
    assert grande == 10.0, "Con muchos tokens manda el precio por millón"

    print("Práctica superada: el trabajo se paga por tokens, con su mínimo.")


if __name__ == "__main__":
    main()