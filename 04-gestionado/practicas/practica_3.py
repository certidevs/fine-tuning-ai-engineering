"""Práctica 3: mensajes repartidos o agrupados, y el cruce entre cobros.

Un modelo importado se factura por ventana de minutos: cada tanda de cinco
minutos se paga entera, lleguen una petición o quinientas. La lección 04 contó
lo que costaba repartir los mensajes del día; aquí se calcula y se compara con
un cobro por token.

Escribe `ventanas(mensajes, lote)`, cuántas tandas de lote hacen falta para
`mensajes` mensajes, redondeando hacia arriba. Levanta `ValueError` con
"lote no positivo" si `lote` es menor que 1.

Escribe `coste_minutos(ventanas_dia, precio_minuto, duracion_min=5,
fijo_mes=0.0)`, el coste de un año: `ventanas_dia * duracion_min * precio_minuto
* 365 + fijo_mes * 12`, redondeado a dos decimales.

Escribe `coste_tokens(mensajes_dia, tokens_por_mensaje, precio_por_millon)`,
`mensajes_dia * 365 * tokens_por_mensaje * precio_por_millon / 1e6`, redondeado
a dos decimales.

Escribe `cruce(precio_minuto, precio_token, tokens_por_mensaje, lote=100,
duracion_min=5, fijo_mes=0.0, tope=200_000)`, el primer número de mensajes al
día, de 100 en 100, a partir del cual el cobro por minutos sale más barato o
igual que el cobro por token. Si nunca sale, devuelve None.

La receta está en la lección 04 del módulo. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta:

    uv run python 04-gestionado/practicas/practica_3.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_3_resuelta.py.
"""

import math


def ventanas(mensajes: int, lote: int) -> int:
    """Cuántas tandas de `lote` mensajes hacen falta."""
    raise NotImplementedError


def coste_minutos(ventanas_dia: int, precio_minuto: float, duracion_min: int = 5,
                  fijo_mes: float = 0.0) -> float:
    """Dólares al año de pagar por ventana."""
    raise NotImplementedError


def coste_tokens(mensajes_dia: int, tokens_por_mensaje: int,
                 precio_por_millon: float) -> float:
    """Dólares al año de pagar por token."""
    raise NotImplementedError


def cruce(precio_minuto: float, precio_token: float, tokens_por_mensaje: int,
          lote: int = 100, duracion_min: int = 5, fijo_mes: float = 0.0,
          tope: int = 200_000):
    """Primer volumen en el que pagar por ventana sale igual o más barato."""
    raise NotImplementedError


CASOS_VENTANAS = [
    # (mensajes, lote), tandas
    ((250, 100), 3),
    ((100, 100), 1),
    ((1, 100), 1),
    ((1_000, 5), 200),
]

CASOS_COSTE = [
    # (ventanas_dia, precio_minuto, duracion_min, fijo_mes), dolares al ano
    ((24, 0.05718, 5, 0.0), 2_504.48),
    ((1, 0.05718, 5, 0.0), 104.35),
    ((24, 0.05, 5, 100.0), 3_390.0),
]


def main():
    for (mensajes, lote), esperado in CASOS_VENTANAS:
        obtenido = ventanas(mensajes, lote)
        assert obtenido == esperado, (
            f"ventanas({mensajes}, {lote}) devolvió {obtenido}"
            f" y debería devolver {esperado}"
        )

    for argumentos, esperado in CASOS_COSTE:
        obtenido = coste_minutos(*argumentos)
        assert obtenido == esperado, (
            f"coste_minutos{argumentos} devolvió {obtenido}"
            f" y debería devolver {esperado}"
        )

    try:
        ventanas(10, 0)
    except ValueError as error:
        assert "lote no positivo" in str(error), str(error)
    else:
        raise AssertionError("ventanas() con lote 0 no ha fallado")

    # Agrupar cuesta menos que repartir, con los mismos mensajes al día.
    repartido = coste_minutos(250, 0.05718)
    agrupado = coste_minutos(1, 0.05718)
    assert agrupado < repartido, "Una tanda al día cuesta menos que una por tanda"

    # Un cobro por token caro se paga mejor que las ventanas con su coste fijo.
    assert coste_tokens(1_000, 100, 50.0) == 1_825.0
    primero = cruce(0.05, 50.0, 100, lote=100, fijo_mes=100.0)
    assert primero == 1_400, (
        f"El cruce con un coste fijo de 100 al mes sale en 1 400, no en {primero}"
    )
    # Sin coste fijo y con un token barato, las ventanas nunca ganan.
    assert cruce(0.05, 0.1, 100) is None, "Con el token barato no hay cruce"

    print("Práctica superada: agrupar abarata y el cruce dice cuándo.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
