"""Práctica 3: la tabla del informe y su decisión.

El informe de la lección lleva dos tablas y una decisión. Aquí se escriben sin
modelos ni ficheros: con encabezados, filas y una lista de condiciones.

Escribe `tabla(encabezado, filas, alineas=None)`, que devuelve las líneas de
una tabla de markdown:

- Una línea por fila, con las celdas separadas por `|` y un espacio, y con la
  barra al principio y al final: `"| base | 6/10 |"`.
- El ancho de cada columna es el del contenido más largo de esa columna,
  encabezado incluido.
- Justifica a la izquierda, salvo que en `alineas` esa columna valga `"r"`,
  entonces a la derecha.
- Entre el encabezado y las filas va la línea del separador, con guiones:
  `"|------|-----|"`, tantos guiones como ancho de columna más dos.
- Con filas vacías devuelve solo el encabezado y su separador.

Escribe `incumple(condiciones)`, la lista de los nombres de las condiciones que
no se cumplen. `condiciones` es una lista de tuplas `(nombre, cumple)`. Con una
lista vacía levanta `ValueError` con "sin condiciones".

Escribe `decision(condiciones)`, `"publicar"` si todas se cumplen y
`"no publicar todavía"` si alguna no.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-evaluacion/practicas/practica_3.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_3_resuelta.py.
"""


def tabla(encabezado, filas, alineas=None) -> list:
    """Las líneas de una tabla de markdown, con su separador."""
    raise NotImplementedError


def incumple(condiciones) -> list:
    """Los nombres de las condiciones que no se cumplen."""
    raise NotImplementedError


def decision(condiciones) -> str:
    """Si se publica o no, según las condiciones."""
    raise NotImplementedError


def main():
    encabezado = ["alternativa", "aciertos"]
    filas = [["base", "6/10"], ["ajustado", "10/10"]]
    esperado = ["| alternativa | aciertos |",
                "|-------------|----------|",
                "| base        | 6/10     |",
                "| ajustado    | 10/10    |"]
    obtenido = tabla(encabezado, filas)
    assert obtenido == esperado, (
        f"tabla() devolvió {obtenido} y debería devolver {esperado}"
    )

    # Con una columna a la derecha, el relleno va delante.
    alineada = tabla(["condición", "medido"], [["mensajes de prueba", "10"]], ["l", "r"])
    assert alineada[-1] == "| mensajes de prueba |     10 |", (
        f"La columna derecha debería quedar así: {alineada[-1]}"
    )

    # Sin filas, el encabezado y su separador.
    vacia = tabla(["a", "b"], [])
    assert vacia == ["| a | b |", "|---|---|"], f"Sin filas devolvió {vacia}"

    # Las condiciones: qué falla y qué se decide.
    condiciones = [("mensajes de prueba", False),
                   ("aciertos del ajustado", True),
                   ("garantías mal repartidas", False)]
    assert incumple(condiciones) == ["mensajes de prueba", "garantías mal repartidas"], (
        f"incumple() devolvió {incumple(condiciones)}"
    )
    assert decision(condiciones) == "no publicar todavía"
    buenas = [("mensajes de prueba", True), ("aciertos del ajustado", True)]
    assert incumple(buenas) == []
    assert decision(buenas) == "publicar"

    try:
        incumple([])
    except ValueError as error:
        assert "sin condiciones" in str(error), str(error)
    else:
        raise AssertionError("incumple([]) no ha fallado")
    try:
        decision([])
    except ValueError as error:
        assert "sin condiciones" in str(error), str(error)
    else:
        raise AssertionError("decision([]) no ha fallado")

    print("Práctica superada: la tabla se escribe y la decisión se comprueba.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
