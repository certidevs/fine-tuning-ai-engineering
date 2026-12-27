"""Práctica 1: etiquetas que coinciden.

El clasificador de Brújula tiene que contestar solo con la categoría. Antes
de comparar lo que responde, quieres perdonar mayúsculas, espacios sobrantes
y tildes, pero nunca aceptar palabras que solo contienen la categoría:
"reenvío" no puede contar como "envio".

Escribe `coincide(salida, esperada)`, que devuelve True cuando `salida` es
exactamente esa categoría, ignorando mayúsculas, espacios exteriores y
tildes. Usa la misma receta que la lección de etiquetas: quitar espacios,
pasar a minúsculas con `casefold`, descomponer con NFD y tirar los signos
diacríticos (la categoría `"Mn"` de `unicodedata`).

Rellena la función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-fundamentos/practicas/practica_1.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_1_resuelta.py.
"""

CASOS = [
    ("envio", "envio", True),
    ("ENVIO", "envio", True),
    (" envio ", "envio", True),
    ("envío", "envio", True),
    ("garantía", "garantia", True),
    ("reenvío", "envio", False),
    ("envio, quizá", "envio", False),
    ("no es envio", "envio", False),
    ("devolucion", "envio", False),
    ("", "envio", False),
    ("cobro", "garantia", False),
]


def coincide(salida: str, esperada: str) -> bool:
    """True si `salida` es la categoría `esperada` tras normalizar.

    Normalizar: espacios exteriores fuera, sin distinguir mayúsculas ni
    tildes. La comparación es exacta: texto añadido o palabra que solo
    contiene la categoría no coinciden.
    """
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
        for salida, esperada, esperado in CASOS:
            obtenido = coincide(salida, esperada)
            assert obtenido == esperado, (
                f"coincide({salida!r}, {esperada!r}) devolvió {obtenido}"
                f" y debería devolver {esperado}"
            )
        print("Práctica superada: las etiquetas coinciden perdonando mayúsculas,"
              " espacios y tildes, y no acepta palabras que solo las contienen.")
