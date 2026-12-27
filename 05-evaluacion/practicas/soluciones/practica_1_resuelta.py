"""Práctica 1 resuelta: la matriz de confusión.

    uv run python 05-evaluacion/practicas/soluciones/practica_1_resuelta.py
"""

REALES = ["producto", "envio", "garantia", "devolucion", "cobro", "envio"]
DICHAS = ["producto", "envio", "cobro", "devolucion", "cobro", "ninguna"]


def matriz(reales, dichas) -> dict:
    """Veces que se dijo cada respuesta para cada categoría real."""
    if len(reales) != len(dichas):
        raise ValueError("longitudes distintas")
    tabla = {}
    for real, dicha in zip(reales, dichas):
        tabla.setdefault(real, {})
        tabla[real][dicha] = tabla[real].get(dicha, 0) + 1
    return tabla


def aciertos(tabla) -> dict:
    """Aciertos por categoría real."""
    return {real: cuentas.get(real, 0) for real, cuentas in tabla.items()}


def acierto(tabla) -> float:
    """Proporción de aciertos sobre el total."""
    total = sum(sum(cuentas.values()) for cuentas in tabla.values())
    if not total:
        return 0.0
    return round(sum(aciertos(tabla).values()) / total, 2)


def peor(tabla) -> tuple:
    """La categoría con menos aciertos y su proporción."""
    if not tabla:
        raise ValueError("sin mensajes")
    bien = aciertos(tabla)
    nombre = min(sorted(bien), key=bien.get)
    total = sum(tabla[nombre].values())
    return nombre, round(bien[nombre] / total, 2)


def main():
    tabla = matriz(REALES, DICHAS)
    esperado = {"producto": {"producto": 1}, "envio": {"envio": 1, "ninguna": 1},
                "garantia": {"cobro": 1}, "devolucion": {"devolucion": 1},
                "cobro": {"cobro": 1}}
    assert tabla == esperado, f"matriz() devolvió {tabla} y debería devolver {esperado}"

    bien = aciertos(tabla)
    assert bien == {"producto": 1, "envio": 1, "garantia": 0,
                    "devolucion": 1, "cobro": 1}, f"aciertos() devolvió {bien}"
    assert acierto(tabla) == 0.67, f"acierto() devolvió {acierto(tabla)} y debería ser 0.67"
    assert peor(tabla) == ("garantia", 0.0), (
        f"peor() devolvió {peor(tabla)} y debería ser ('garantia', 0.0)"
    )

    vacia = {}
    assert aciertos(vacia) == {}
    assert acierto(vacia) == 0.0
    try:
        peor(vacia)
    except ValueError as error:
        assert "sin mensajes" in str(error), str(error)
    else:
        raise AssertionError("peor() con la matriz vacía no ha fallado")

    try:
        matriz(["a"], ["a", "b"])
    except ValueError as error:
        assert "longitudes distintas" in str(error), str(error)
    else:
        raise AssertionError("matriz() con listas de distinto largo no ha fallado")

    perfectas = matriz(["cobro", "envio"], ["cobro", "envio"])
    assert peor(perfectas) == ("cobro", 1.0), (
        f"Con dos aciertos de dos, peor() debería ser ('cobro', 1.0): {peor(perfectas)}"
    )

    print("Práctica superada: la matriz dice dónde se equivoca el modelo.")


if __name__ == "__main__":
    main()