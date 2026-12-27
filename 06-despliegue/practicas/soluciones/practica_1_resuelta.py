"""Práctica 1 resuelta: cuánta memoria ahorra cuantizar.

    uv run python 06-despliegue/practicas/soluciones/practica_1_resuelta.py
"""

BITS_VALIDOS = (2, 4, 8, 16)


def comprobar(n_pesos: int, bits: int) -> None:
    """Los números de las tres funciones, con sus mensajes."""
    if n_pesos < 0:
        raise ValueError("sin pesos")
    if bits not in BITS_VALIDOS:
        raise ValueError("bits no admitidos")


def megas(n_pesos: int, bits: int) -> float:
    """Megabytes que ocupan esos pesos con esa precisión."""
    comprobar(n_pesos, bits)
    return round(n_pesos * bits / 8 / 1_000_000, 2)


def ahorro(bits: int) -> float:
    """Porcentaje de memoria ahorrada frente a los 32 bits."""
    if bits not in BITS_VALIDOS:
        raise ValueError("bits no admitidos")
    return round(100 * (1 - bits / 32), 1)


def cuantos_pesos(megas_disponibles: float, bits: int) -> int:
    """Cuántos pesos caben en ese espacio."""
    if megas_disponibles <= 0:
        raise ValueError("presupuesto no positivo")
    if bits not in BITS_VALIDOS:
        raise ValueError("bits no admitidos")
    return int(megas_disponibles * 1_000_000 * 8 / bits)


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

    assert megas(1_000_000, 2) < megas(1_000_000, 4) < megas(1_000_000, 8)
    print("Práctica superada: cuantizar guarda los pesos en menos sitio.")


if __name__ == "__main__":
    main()