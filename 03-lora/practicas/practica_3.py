"""Práctica 3: cuánto pesa un adaptador y qué rango cabe.

La lección 02 midió el fichero de cada adaptador en pantalla. Aquí se calcula
sin descargar nada, con las dimensiones de la capa y el rango.

Escribe `parametros_adaptador(filas, columnas, rango)`, que devuelve cuántos
números guarda un adaptador LoRA en una capa de `filas x columnas`: dos
matrices de `rango x columnas` y `filas x rango`, es decir
`2 * rango * (filas + columnas)`.

Escribe `megas_adaptador(filas, columnas, rango, bytes_por_numero=4)`, que
devuelve el tamaño del fichero en megabytes (un millón de números), redondeado
a dos decimales.

Escribe `elegir_rango(filas, columnas, presupuesto_megas, rangos=(1, 2, 4, 8,
16, 32))`, que devuelve el rango más grande de la lista que cabe en el
presupuesto, y 0 si no cabe ninguno. Compara con el tamaño exacto, no con el
redondeado.

Los tres levantan `ValueError` con el texto "dimensiones no positivas" si
alguna dimensión o el rango son menores que 1, y `elegir_rango` levanta además
"presupuesto no positivo" si el presupuesto es menor o igual que cero.

La receta está en la lección 02 del módulo, donde se cuenta lo que se guarda
con rango 8. Rellena las funciones donde pone `raise NotImplementedError` y
ejecuta:

    uv run python 03-lora/practicas/practica_3.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_3_resuelta.py.
"""

RANGOS = (1, 2, 4, 8, 16, 32)


def parametros_adaptador(filas: int, columnas: int, rango: int) -> int:
    """Cuántos números guarda el adaptador en una capa."""
    raise NotImplementedError


def megas_adaptador(filas: int, columnas: int, rango: int,
                    bytes_por_numero: int = 4) -> float:
    """Cuántos megabytes ocupa el adaptador de esa capa."""
    raise NotImplementedError


def elegir_rango(filas: int, columnas: int, presupuesto_megas: float,
                 rangos=RANGOS) -> int:
    """El rango más grande que cabe en el presupuesto; 0 si no cabe ninguno."""
    raise NotImplementedError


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

    # El rango más grande que cabe, y el cero cuando no cabe ninguno.
    assert elegir_rango(1024, 1024, 0.5) == 16, "Con medio MB cabe el rango 16, no el 32"
    assert elegir_rango(1024, 1024, 0.14) == 8, "Con 0,14 MB cabe el 8 y no el 16"
    assert elegir_rango(1024, 1024, 0.001) == 0, "Sin presupuesto no hay rango"
    assert elegir_rango(1024, 1024, 100.0) == 32, "Se queda en el último de la lista"

    # Duplicar el rango duplica los números guardados en la capa.
    pequeno = parametros_adaptador(512, 512, 4)
    grande = parametros_adaptador(512, 512, 8)
    assert grande == pequeno * 2, "El rango 8 guarda el doble que el 4 en la misma capa"

    print("Práctica superada: el rango decide el tamaño del adaptador.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
