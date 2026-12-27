"""Código de la lección "Modelo abierto o servicio gestionado: comparar en un caso". Mensajes repartidos o agrupados.

Un modelo importado se factura por ventana de cinco minutos. Cuanto más
agrupadas lleguen las peticiones, menos ventanas se pagan: aquí se ve el coste
de repartir los mensajes del día frente a agruparlos.

    uv run python ventanas.py

No llama a ninguna API ni descarga nada: el flujo de GitHub lo ejecuta.
"""

MINUTO = 0.05718  # USD por minuto activo y unidad de modelo, Bedrock, EE. UU.

REPARTOS = [
    ("250 mensajes repartidos en las 24 horas", 250),
    ("agrupados cada hora", 24),
    ("agrupados una vez al día", 1),
]


def coste(reparto, ventanas, precio_minuto=MINUTO):
    """Minutos facturados y dólares al año de un reparto."""
    minutos = ventanas * 5  # cada ventana facturada es de 5 minutos
    return minutos, minutos * 365 * precio_minuto


if __name__ == "__main__":
    for reparto, ventanas in REPARTOS:
        minutos, anual = coste(reparto, ventanas)
        print(f"{reparto:41} {minutos:5} min al día, {anual:>6.0f} USD al año")
