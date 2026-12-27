"""Práctica 1: limpia los números de pedido.

Antes de enviar un mensaje a la API se quita el número de pedido, porque el
modelo puede repetirlo o inventar otro. Escribe `limpiar(texto)`, que borra
de un texto las referencias a números de pedido y deja el resto intacto:

- Borra el número y las palabras que lo acompañan ("es", "nº", "número",
  "num."), pero conserva la palabra "pedido" o "pedidos" con su mayúscula
  original: "El pedido 56128 llegó tarde" pasa a "El pedido llegó tarde".
- Acepta el número con almohadilla: "pedido#9999" queda "pedido".
- Un número suelto, sin la palabra "pedido", no se toca.
- Al final, deja los espacios dobles como espacios simples.

La receta está en la lección: `re.sub` con un patrón y una función que
devuelve la palabra conservando su caso. Rellena la función donde pone
`raise NotImplementedError` y ejecuta:

    uv run python 02-datos/practicas/practica_1.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_1_resuelta.py.
"""

import re

CASOS = [
    ("El pedido 56128 llegó tarde", "El pedido llegó tarde"),
    ("Pedido nº 12345 no ha llegado", "Pedido no ha llegado"),
    ("mi pedido#9999 sigue sin noticias", "mi pedido sigue sin noticias"),
    ("El pedido es 44321, ¿dónde está?", "El pedido, ¿dónde está?"),
    ("Llegó el 56128 sin avisar", "Llegó el 56128 sin avisar"),
    ("El PEDIDO 77777 ya venía", "El PEDIDO ya venía"),
    ("Sin números aquí", "Sin números aquí"),
    ("Pedidos 11111 y 22222", "Pedidos y 22222"),
    ("Reviso el pedido 12345  otra vez", "Reviso el pedido otra vez"),
]


def limpiar(texto: str) -> str:
    """Devuelve `texto` sin las referencias a números de pedido."""
    raise NotImplementedError


def quedan_sin_resolver():
    """Nombres de las funciones del fichero que siguen sin resolver."""
    import inspect
    import types

    return [
        nombre for nombre, objeto in list(globals().items())
        if isinstance(objeto, types.FunctionType)
        and objeto.__module__ == __name__
        and objeto is not quedan_sin_resolver
        and "NotImplementedError" in inspect.getsource(objeto)
    ]


if __name__ == "__main__":
    sin_resolver = quedan_sin_resolver()
    if sin_resolver:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: "
            + ", ".join(sin_resolver)
            + ". El enunciado está al principio del fichero y la solución,"
            " en soluciones/."
        )
        for entrada, esperado in CASOS:
            obtenido = limpiar(entrada)
            assert obtenido == esperado, (
                f"limpiar({entrada!r}) devolvió {obtenido!r}"
                f" y debería devolver {esperado!r}"
            )
        print("Práctica superada: los números de pedido fuera, el mensaje intacto.")
