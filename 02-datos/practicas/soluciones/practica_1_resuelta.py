"""Práctica 1 resuelta: limpia los números de pedido.

Las mismas funciones y comprobaciones que practica_1.py, con la función hecha.

    uv run python 02-datos/practicas/soluciones/practica_1_resuelta.py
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
    patron = re.compile(
        r"\b(pedidos?)(\s+(?:es|n[.º°o]*|número|num\.?|#))?\s*#?\s*\d{3,}\b",
        re.IGNORECASE,
    )

    def conservar(coincidencia):
        palabra = coincidencia.group(1)
        return palabra if palabra[0].isupper() else palabra.lower()

    resultado = patron.sub(conservar, texto)
    return re.sub(r" +", " ", resultado)


if __name__ == "__main__":
    for entrada, esperado in CASOS:
        obtenido = limpiar(entrada)
        assert obtenido == esperado, (
            f"limpiar({entrada!r}) devolvió {obtenido!r}"
            f" y debería devolver {esperado!r}"
        )
    print("Práctica superada: los números de pedido fuera, el mensaje intacto.")