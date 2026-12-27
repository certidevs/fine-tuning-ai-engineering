"""Práctica 1: cuánta memoria ahorra cuantizar.

La lección midió los megabytes del modelo en 32, 16, 8 y 4 bits. Aquí se
calcula con el número de pesos y los bits, sin descargar nada. Los bits que se
admiten son 2, 4, 8 y 16: con 32 no se ahorra nada.

Escribe `megas(n_pesos, bits)`, los megabytes (un millón de bytes) que ocupan
`n_pesos` pesos de `bits` bits: `n_pesos * bits / 8 / 1e6`, redondeado a dos
decimales.

Escribe `ahorro(bits)`, el porcentaje de memoria que se ahorra frente a los
32 bits de siempre, con un decimal: `round(100 * (1 - bits / 32), 1)`.

Escribe `cuantos_pesos(megas_disponibles, bits)`, cuántos pesos caben en ese
espacio: entero de `megas_disponibles * 1e6 * 8 / bits`.

Los tres levantan `ValueError`: `sin pesos` si `n_pesos` es negativo,
`bits no admitidos` si `bits` no está en la lista, y `presupuesto no positivo`
si el espacio es menor o igual que cero.

La receta está en la lección 02 del módulo. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta:

    uv run python 06-despliegue/practicas/practica_1.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_1_resuelta.py.
"""

BITS_VALIDOS = (2, 4, 8, 16)


def megas(n_pesos: int, bits: int) -> float:
    """Megabytes que ocupan esos pesos con esa precisión."""
    raise NotImplementedError


def ahorro(bits: int) -> float:
    """Porcentaje de memoria ahorrada frente a los 32 bits."""
    raise NotImplementedError


def cuantos_pesos(megas_disponibles: float, bits: int) -> int:
    """Cuántos pesos caben en ese espacio."""
    raise NotImplementedError


def main():
    for n_pesos, bits, esperado in ((1_000_000, 4, 0.5), (1_000_000, 2, 0.25),
                                    (1_000_000, 16, 2.0), (800_000_000, 4, 400.0),
                                    (10, 8, 0.0)):
        obtenido = megas(n_pesos, bits)
        assert obtenido == esperado, (
            f"megas({n_pesos}, {bits}) devolvió {obtenido} y debería devolver {esperado}"
        )

    for bits, esperado in ((4, 87.5), (8, 75.0), (16, 50.0), (2, 93.8)):
        obtenido = ahorro(bits)
        assert obtenido == esperado, (
            f"ahorro({bits}) devolvió {obtenido} y debería devolver {esperado}"
        )

    for espacio, bits, esperado in ((0.5, 4, 1_000_000), (2.0, 16, 1_000_000),
                                    (400.0, 8, 400_000_000)):
        obtenido = cuantos_pesos(espacio, bits)
        assert obtenido == esperado, (
            f"cuantos_pesos({espacio}, {bits}) devolvió {obtenido}"
            f" y debería devolver {esperado}"
        )

    casos_malos = [
        ("megas", (-1, 4), "sin pesos"),
        ("megas", (10, 3), "bits no admitidos"),
        ("megas", (10, 32), "bits no admitidos"),
        ("ahorro", (32,), "bits no admitidos"),
        ("cuantos", (0.0, 4), "presupuesto no positivo"),
        ("cuantos", (-1.0, 4), "presupuesto no positivo"),
    ]
    funciones = {"megas": megas, "ahorro": ahorro, "cuantos": cuantos_pesos}
    for nombre, argumentos, mensaje in casos_malos:
        try:
            funciones[nombre](*argumentos)
        except ValueError as error:
            assert mensaje in str(error), f"Debería decir {mensaje!r} y dice {str(error)!r}"
        else:
            raise AssertionError(f"{nombre}{argumentos} no ha levantado ValueError")

    # Menos bits, menos memoria: la cuenta va en esa dirección.
    assert megas(1_000_000, 2) < megas(1_000_000, 4) < megas(1_000_000, 8)
    print("Práctica superada: cuantizar guarda los pesos en menos sitio.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
