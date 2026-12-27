"""Práctica 3 resuelta: cuánto pesa un adaptador y qué rango cabe.

    uv run python 03-lora/practicas/soluciones/practica_3_resuelta.py
"""

RANGOS = (1, 2, 4, 8, 16, 32)


def parametros_adaptador(filas: int, columnas: int, rango: int) -> int:
    """Cuántos números guarda el adaptador en una capa."""
    if filas < 1 or columnas < 1 or rango < 1:
        raise ValueError("dimensiones no positivas")
    return 2 * rango * (filas + columnas)


def megas_exactos(filas: int, columnas: int, rango: int,
                  bytes_por_numero: int = 4) -> float:
    """El tamaño exacto, sin redondear, en megabytes."""
    return parametros_adaptador(filas, columnas, rango) * bytes_por_numero / 1_000_000


def megas_adaptador(filas: int, columnas: int, rango: int,
                    bytes_por_numero: int = 4) -> float:
    """Cuántos megabytes ocupa el adaptador de esa capa."""
    return round(megas_exactos(filas, columnas, rango, bytes_por_numero), 2)


def elegir_rango(filas: int, columnas: int, presupuesto_megas: float,
                 rangos=RANGOS) -> int:
    """El rango más grande que cabe en el presupuesto; 0 si no cabe ninguno."""
    if presupuesto_megas <= 0:
        raise ValueError("presupuesto no positivo")
    elegidos = [rango for rango in rangos
                if megas_exactos(filas, columnas, rango) <= presupuesto_megas]
    return max(elegidos) if elegidos else 0


CASOS = [
    # filas, columnas, rango, numeros guardados, megabytes
    (1024, 1024, 8, 32768, 0.13),
    (3584, 512, 4, 32768, 0.13),
    (512, 512, 1, 2048, 0.01),
    (3584, 512, 32, 262144, 1.05),
]

CASOS_MALOS = [
    ("parametros", (0, 512, 8), "dimensiones no positivas"),
    ("parametros", (512, 0, 8), "dimensiones no positivas"),
    ("parametros", (512, 512, 0), "dimensiones no positivas"),
    ("megas", (512, 512, -4), "dimensiones no positivas"),
    ("elegir", (512, 512, 0.0), "presupuesto no positivo"),
]


def main():
    for filas, columnas, rango, numeros, megas in CASOS:
        obtenido = parametros_adaptador(filas, columnas, rango)
        assert obtenido == numeros, (
            f"parametros_adaptador({filas}, {columnas}, {rango}) devolvió"
            f" {obtenido} y debería devolver {numeros}"
        )
        tamano = megas_adaptador(filas, columnas, rango)
        assert tamano == megas, (
            f"megas_adaptador({filas}, {columnas}, {rango}) devolvió {tamano}"
            f" y debería devolver {megas}"
        )

    funciones = {"parametros": parametros_adaptador, "megas": megas_adaptador,
                 "elegir": elegir_rango}
    for nombre, argumentos, mensaje in CASOS_MALOS:
        try:
            funciones[nombre](*argumentos)
        except ValueError as error:
            assert mensaje in str(error), f"Debería decir {mensaje!r} y dice {str(error)!r}"
        else:
            raise AssertionError(f"{nombre}{argumentos} no ha levantado ValueError")

    assert elegir_rango(1024, 1024, 0.5) == 16, "Con medio MB cabe el rango 16, no el 32"
    assert elegir_rango(1024, 1024, 0.14) == 8, "Con 0,14 MB cabe el 8 y no el 16"
    assert elegir_rango(1024, 1024, 0.001) == 0, "Sin presupuesto no hay rango"
    assert elegir_rango(1024, 1024, 100.0) == 32, "Se queda en el último de la lista"

    pequeno = parametros_adaptador(512, 512, 4)
    grande = parametros_adaptador(512, 512, 8)
    assert grande == pequeno * 2, "El rango 8 guarda el doble que el 4 en la misma capa"

    print("Práctica superada: el rango decide el tamaño del adaptador.")


if __name__ == "__main__":
    main()