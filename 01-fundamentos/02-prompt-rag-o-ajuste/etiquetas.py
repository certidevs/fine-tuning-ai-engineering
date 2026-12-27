"""Código de la lección "Prompt, recuperación o ajuste fino: cómo decidir".

Normaliza mayúsculas, espacios y tildes antes de comparar una etiqueta, sin
aceptar palabras que solo contienen la categoría.
"""

import unicodedata


def normalizar(texto: str) -> str:
    base = unicodedata.normalize("NFD", texto.strip().casefold())
    return "".join(
        caracter for caracter in base
        if unicodedata.category(caracter) != "Mn"
    )


for salida, esperada in [
    ("garantía", "garantia"),
    ("ENVIO\n", "envio"),
    ("reenvío", "envio"),
]:
    coincide = normalizar(salida) == normalizar(esperada)
    print(f"{salida!r} -> {normalizar(salida)!r} | coincide={coincide}")