"""Práctica 3: la muestra semanal de vigilancia.

La lección tomaba veinte mensajes cada semana: los mensajes nuevos corregidos a
mano y, para completar, mensajes de la validación barajados. Aquí se hace el
reparto y el aviso.

Escribe `muestra(de_siempre, nuevas, tamano=20)`, la muestra de la semana: los
`nuevas` delante y, hasta completar `tamano`, los primeros de `de_siempre`. Si
`nuevas` tiene más mensajes que el tamaño, levanta `ValueError` con
"demasiados mensajes nuevos".

Escribe `aciertos(tamano, fallos)`, cuántos aciertos hay: el tamaño menos el
número de fallos. Con `tamano` menor que 1 levanta `ValueError` con
"muestra vacía".

Escribe `avisa(bien, umbral=18)`, True si hay que avisar, es decir si `bien` es
menor que el umbral. Con un umbral negativo levanta `ValueError` con
"umbral no positivo".

Escribe `semanas(mensajes, repartos)`, la lista de trozos con esos tamaños, en
orden. Si los tamaños no suman el número de mensajes, levanta `ValueError` con
"reparto incompleto".

La receta está en la lección 05 del módulo. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta:

    uv run python 06-despliegue/practicas/practica_3.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_3_resuelta.py.
"""


def muestra(de_siempre, nuevas, tamano: int = 20) -> list:
    """La muestra de la semana: los nuevos y, hasta completar, los de siempre."""
    raise NotImplementedError


def aciertos(tamano: int, fallos) -> int:
    """Cuántos aciertos hay en la muestra."""
    raise NotImplementedError


def avisa(bien: int, umbral: int = 18) -> bool:
    """Si la muestra está por debajo del umbral."""
    raise NotImplementedError


def semanas(mensajes, repartos) -> list:
    """Los trozos de la lista, con esos tamaños."""
    raise NotImplementedError


DE_SESIEMPRE = [f"viejo-{i}" for i in range(1, 26)]
NUEVAS = ["bici-1", "bici-2"]


def main():
    semana = muestra(DE_SESIEMPRE, NUEVAS)
    assert len(semana) == 20, f"La muestra debería tener 20, tiene {len(semana)}"
    assert semana[:2] == NUEVAS, "Los mensajes nuevos van delante"
    assert semana[2:] == DE_SESIEMPRE[:18], "El resto son los de siempre, en orden"

    completa = muestra(DE_SESIEMPRE, [f"n-{i}" for i in range(20)])
    assert completa == [f"n-{i}" for i in range(20)], "Con veinte nuevos no hace falta rellenar"
    try:
        muestra(DE_SESIEMPRE, [f"n-{i}" for i in range(21)])
    except ValueError as error:
        assert "demasiados mensajes nuevos" in str(error), str(error)
    else:
        raise AssertionError("muestra() con más nuevos que tamaño no ha fallado")

    assert aciertos(20, ["uno", "dos", "tres"]) == 17
    assert aciertos(20, []) == 20
    try:
        aciertos(0, [])
    except ValueError as error:
        assert "muestra vacía" in str(error), str(error)
    else:
        raise AssertionError("aciertos() con muestra vacía no ha fallado")

    assert avisa(17) is True, "Diecisiete de veinte avisa"
    assert avisa(18) is False, "Dieciocho de veinte ya no avisa"
    assert avisa(19, umbral=20) is True
    try:
        avisa(5, umbral=-1)
    except ValueError as error:
        assert "umbral no positivo" in str(error), str(error)
    else:
        raise AssertionError("avisa() con umbral negativo no ha fallado")

    trozos = semanas([1, 2, 3, 4, 5, 6], [1, 2, 3])
    assert trozos == [[1], [2, 3], [4, 5, 6]], f"semanas() devolvió {trozos}"
    assert semanas([], []) == [], "Sin mensajes no hay trozos"
    try:
        semanas([1, 2, 3], [1, 1])
    except ValueError as error:
        assert "reparto incompleto" in str(error), str(error)
    else:
        raise AssertionError("semanas() con un reparto que no cuadra no ha fallado")

    print("Práctica superada: la muestra semanal sale y el aviso salta a tiempo.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
