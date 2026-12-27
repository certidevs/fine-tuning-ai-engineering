"""Práctica 1: la matriz de confusión.

La lección cruzó las respuestas dichas con las reales y sacó una fila por
cada categoría. Aquí se hace el recuento y se mira qué categoría sale peor.

Escribe `matriz(reales, dichas)`, que devuelve un diccionario
`{real: {dicha: veces}}` solo con las reales que aparecen, y dentro solo las
dichas que aparecen para esa real. Las dos listas van en el mismo orden y, si
no tienen la misma longitud, levanta `ValueError` con "longitudes distintas".

Escribe `aciertos(matriz)`, que devuelve `{real: aciertos}` contando las
respuestas que coinciden con su real, y `acierto(matriz)`, la misma cosa como
proporción entre 0 y 1, con dos decimales. Con la matriz vacía devuelve
`{}` y `0.0`, respectivamente.

Escribe `peor(matriz)`, una tupla con la categoría con menos aciertos y su
proporción. En empate, la que aparece antes al ordenar los nombres. Con la
matriz vacía levanta `ValueError` con "sin mensajes".

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-evaluacion/practicas/practica_1.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_1_resuelta.py.
"""

REALES = ["producto", "envio", "garantia", "devolucion", "cobro", "envio"]
DICHAS = ["producto", "envio", "cobro", "devolucion", "cobro", "ninguna"]


def matriz(reales, dichas) -> dict:
    """Veces que se dijo cada respuesta para cada categoría real."""
    raise NotImplementedError


def aciertos(matriz) -> dict:
    """Aciertos por categoría real."""
    raise NotImplementedError


def acierto(matriz) -> float:
    """Proporción de aciertos sobre el total."""
    raise NotImplementedError


def peor(matriz) -> tuple:
    """La categoría con menos aciertos y su proporción."""
    raise NotImplementedError


def main():
    tabla = matriz(REALES, DICHAS)
    esperado = {"producto": {"producto": 1}, "envio": {"envio": 1, "ninguna": 1},
                "garantia": {"cobro": 1}, "devolucion": {"devolucion": 1},
                "cobro": {"cobro": 1}}
    assert tabla == esperado, f"matriz() devolvió {tabla} y debería devolver {esperado}"

    bien = aciertos(tabla)
    assert bien == {"producto": 1, "envio": 1, "garantia": 0,
                    "devolucion": 1, "cobro": 1}, (
        f"aciertos() devolvió {bien}"
    )
    assert acierto(tabla) == 0.67, f"acierto() devolvió {acierto(tabla)} y debería ser 0.67"
    assert peor(tabla) == ("garantia", 0.0), (
        f"peor() devolvió {peor(tabla)} y debería ser ('garantia', 0.0)"
    )

    # Con la matriz vacía no se divide entre cero.
    vacia = {}
    assert aciertos(vacia) == {}
    assert acierto(vacia) == 0.0
    try:
        peor(vacia)
    except ValueError as error:
        assert "sin mensajes" in str(error), str(error)
    else:
        raise AssertionError("peor() con la matriz vacía no ha fallado")

    # Longitudes distintas, con su mensaje.
    try:
        matriz(["a"], ["a", "b"])
    except ValueError as error:
        assert "longitudes distintas" in str(error), str(error)
    else:
        raise AssertionError("matriz() con listas de distinto largo no ha fallado")

    # Un modelo perfecto no tiene peor categoría que las demás.
    perfectas = matriz(["cobro", "envio"], ["cobro", "envio"])
    assert peor(perfectas) == ("cobro", 1.0), (
        f"Con dos aciertos de dos, peor() debería ser ('cobro', 1.0): {peor(perfectas)}"
    )

    print("Práctica superada: la matriz dice dónde se equivoca el modelo.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
