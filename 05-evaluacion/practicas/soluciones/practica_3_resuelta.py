"""Práctica 3 resuelta: la tabla del informe y su decisión.

    uv run python 05-evaluacion/practicas/soluciones/practica_3_resuelta.py
"""


def tabla(encabezado, filas, alineas=None) -> list:
    """Las líneas de una tabla de markdown, con su separador."""
    alineas = list(alineas) if alineas else ["l"] * len(encabezado)
    anchos = [max(len(str(celda)) for celda in [encabezado[i]] +
                  [fila[i] for fila in filas]) for i in range(len(encabezado))]

    def celda(valor, ancho, alineacion):
        texto = str(valor)
        return texto.rjust(ancho) if alineacion == "r" else texto.ljust(ancho)

    lineas = ["| " + " | ".join(celda(encabezado[i], anchos[i], alineas[i])
                                for i in range(len(encabezado))) + " |",
              "|" + "|".join("-" * (ancho + 2) for ancho in anchos) + "|"]
    for fila in filas:
        lineas.append("| " + " | ".join(celda(fila[i], anchos[i], alineas[i])
                                        for i in range(len(encabezado))) + " |")
    return lineas


def incumple(condiciones) -> list:
    """Los nombres de las condiciones que no se cumplen."""
    if not condiciones:
        raise ValueError("sin condiciones")
    return [nombre for nombre, cumple in condiciones if not cumple]


def decision(condiciones) -> str:
    """Si se publica o no, según las condiciones."""
    return "publicar" if not incumple(condiciones) else "no publicar todavía"


def main():
    encabezado = ["alternativa", "aciertos"]
    filas = [["base", "6/10"], ["ajustado", "10/10"]]
    esperado = ["| alternativa | aciertos |",
                "|-------------|----------|",
                "| base        | 6/10     |",
                "| ajustado    | 10/10    |"]
    obtenido = tabla(encabezado, filas)
    assert obtenido == esperado, f"tabla() devolvió {obtenido} y debería devolver {esperado}"

    alineada = tabla(["condición", "medido"], [["mensajes de prueba", "10"]], ["l", "r"])
    assert alineada[-1] == "| mensajes de prueba |     10 |", (
        f"La columna derecha debería quedar así: {alineada[-1]}"
    )

    vacia = tabla(["a", "b"], [])
    assert vacia == ["| a | b |", "|---|---|"], f"Sin filas devolvió {vacia}"

    condiciones = [("mensajes de prueba", False),
                   ("aciertos del ajustado", True),
                   ("garantías mal repartidas", False)]
    assert incumple(condiciones) == ["mensajes de prueba", "garantías mal repartidas"]
    assert decision(condiciones) == "no publicar todavía"
    buenas = [("mensajes de prueba", True), ("aciertos del ajustado", True)]
    assert incumple(buenas) == []
    assert decision(buenas) == "publicar"

    for funcion in (incumple, decision):
        try:
            funcion([])
        except ValueError as error:
            assert "sin condiciones" in str(error), str(error)
        else:
            raise AssertionError(f"{funcion.__name__}([]) no ha fallado")

    print("Práctica superada: la tabla se escribe y la decisión se comprueba.")


if __name__ == "__main__":
    main()