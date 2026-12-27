"""Práctica 2 resuelta: las sondas y sus regresiones.

    uv run python 05-evaluacion/practicas/soluciones/practica_2_resuelta.py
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
    texto = respuesta.lower().strip()
    esperado = esperado.lower().strip()
    return esperado in texto if contiene else texto == esperado


def superadas(sondas, respuestas) -> set:
    """Los nombres de las sondas que pasan."""
    if len(sondas) != len(respuestas):
        raise ValueError("longitudes distintas")
    return {nombre for (nombre, esperado, contiene), respuesta in zip(sondas, respuestas)
            if pasa(esperado, respuesta, contiene)}


def comparar(antes, despues) -> tuple:
    """Las regresiones y las mejoras, en el orden de las sondas."""
    perdidas = [nombre for nombre, _, _ in SONDAS if nombre in antes - despues]
    mejoras = [nombre for nombre, _, _ in SONDAS if nombre in despues - antes]
    return perdidas, mejoras


def main():
    assert pasa("hola", "  ¡HOLA!  ", True) is True
    assert pasa("hola", "adiós", True) is False
    assert pasa("56", "56") is True
    assert pasa("56", "son 56.") is False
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

    assert comparar(partida, partida) == ([], [])

    exacta = [("numero", " 56 ", False)]
    assert superadas(exacta, ["56"]) == {"numero"}
    assert superadas(exacta, ["56."]) == set()

    assert superadas(SONDAS, ["", "", "", ""]) == set()

    print("Práctica superada: las sondas dicen qué se ha roto y qué se ha ganado.")


if __name__ == "__main__":
    main()