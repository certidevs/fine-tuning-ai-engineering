"""Práctica 3 resuelta: mensajes repartidos o agrupados, y el cruce entre cobros.

    uv run python 04-gestionado/practicas/soluciones/practica_3_resuelta.py
"""

import math


def ventanas(mensajes: int, lote: int) -> int:
    """Cuántas tandas de `lote` mensajes hacen falta."""
    if lote < 1:
        raise ValueError("lote no positivo")
    return math.ceil(mensajes / lote)


def coste_minutos(ventanas_dia: int, precio_minuto: float, duracion_min: int = 5,
                  fijo_mes: float = 0.0) -> float:
    """Dólares al año de pagar por ventana."""
    return round(ventanas_dia * duracion_min * precio_minuto * 365 + fijo_mes * 12, 2)


def coste_tokens(mensajes_dia: int, tokens_por_mensaje: int,
                 precio_por_millon: float) -> float:
    """Dólares al año de pagar por token."""
    return round(mensajes_dia * 365 * tokens_por_mensaje * precio_por_millon / 1e6, 2)


def cruce(precio_minuto: float, precio_token: float, tokens_por_mensaje: int,
          lote: int = 100, duracion_min: int = 5, fijo_mes: float = 0.0,
          tope: int = 200_000):
    """Primer volumen en el que pagar por ventana sale igual o más barato."""
    for mensajes in range(lote, tope + 1, lote):
        por_ventana = coste_minutos(ventanas(mensajes, lote), precio_minuto,
                                    duracion_min, fijo_mes)
        por_token = coste_tokens(mensajes, tokens_por_mensaje, precio_token)
        if por_ventana <= por_token:
            return mensajes
    return None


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

    repartido = coste_minutos(250, 0.05718)
    agrupado = coste_minutos(1, 0.05718)
    assert agrupado < repartido, "Una tanda al día cuesta menos que una por tanda"

    assert coste_tokens(1_000, 100, 50.0) == 1_825.0
    primero = cruce(0.05, 50.0, 100, lote=100, fijo_mes=100.0)
    assert primero == 1_400, (
        f"El cruce con un coste fijo de 100 al mes sale en 1 400, no en {primero}"
    )
    assert cruce(0.05, 0.1, 100) is None, "Con el token barato no hay cruce"

    print("Práctica superada: agrupar abarata y el cruce dice cuándo.")


if __name__ == "__main__":
    main()