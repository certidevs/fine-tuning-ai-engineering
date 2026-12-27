"""Práctica 2: las sondas y sus regresiones.

La lección preguntó seis sondas a dos modelos y comparó qué pasaba cada una.
Aquí se hace la comparación con respuestas ya escritas.

Escribe `pasa(esperado, respuesta, contiene=False)`: con `contiene=True` vale
si `esperado` aparece en la respuesta, quitando los espacios del principio y
del final y poniéndola en minúsculas; con `contiene=False` vale solo si la
respuesta, tratada igual, es exactamente `esperado`.

Escribe `superadas(sondas, respuestas)`, el conjunto de los nombres de las
sondas que pasan. `sondas` es una lista de tuplas
`(nombre, esperado, contiene)` y `respuestas`, una lista de respuestas en el
mismo orden.

Escribe `comparar(antes, despues)`, una tupla con dos listas: las regresiones
(las que pasaban y ya no) y las mejoras (las que no pasaban y ahora sí), cada
una en el orden en que aparecen en las sondas.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-evaluacion/practicas/practica_2.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_2_resuelta.py.
"""

SONDAS = [
    ("saludo", "hola", True),
    ("traduccion", "montaña", False),
    ("calculo", "56", False),
    ("pedido", "56128", False),
]

PARTIDA = ["¡Hola! ¿En qué puedo ayudarte?", "Montana", "56", "56128"]
AJUSTADO = ["hola, ¿qué necesitas?", "montaña", "56", "56128 y más información"]


def pasa(esperado: str, respuesta: str, contiene: bool = False) -> bool:
    """Si una respuesta supera la sonda."""
    raise NotImplementedError


def superadas(sondas, respuestas) -> set:
    """Los nombres de las sondas que pasan."""
    raise NotImplementedError


def comparar(antes, despues) -> tuple:
    """Las regresiones y las mejoras, en el orden de las sondas."""
    raise NotImplementedError


def main():
    assert pasa("hola", "  ¡HOLA!  ", True) is True
    assert pasa("hola", "adiós", True) is False
    assert pasa("56", "56") is True
    assert pasa("56", "son 56.") is False, "Sin contiene hay que comparar exactamente"
    assert pasa("montaña", "  MONTAÑA ") is True

    partida = superadas(SONDAS, PARTIDA)
    ajustado = superadas(SONDAS, AJUSTADO)
    assert partida == {"saludo", "calculo", "pedido"}, f"La partida pasa {sorted(partida)}"
    assert ajustado == {"saludo", "traduccion", "calculo"}, (
        f"El ajustado pasa {sorted(ajustado)}"
    )

    perdidas, mejoras = comparar(partida, ajustado)
    assert perdidas == ["pedido"], f"Regresiones: se esperaba ['pedido'] y salió {perdidas}"
    assert mejoras == ["traduccion"], f"Mejoras: se esperaba ['traduccion'] y salió {mejoras}"

    # Comparar una lista consigo misma no da regresiones ni mejoras.
    assert comparar(partida, partida) == ([], [])

    # Con una sonda que exige texto exacto, los espacios de más ya no valen.
    exacta = [("numero", " 56 ", False)]
    assert superadas(exacta, ["56"]) == {"numero"}
    assert superadas(exacta, ["56."]) == set()

    # Con una respuesta que no es la esperada, ninguna sonda pasa.
    assert superadas(SONDAS, ["", "", "", ""]) == set()

    print("Práctica superada: las sondas dicen qué se ha roto y qué se ha ganado.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
