"""Práctica 3: audita las sintéticas contra su origen.

Cada variante guarda el identificador de su mensaje de origen y hereda su
categoría. Escribe `revisar(sinteticos, originales)`, que recibe las filas
de las sintéticas (`id`, `origen_id`, `categoria`, `texto`) y las de los
originales (`mensaje_id`, `categoria`, `texto`), y devuelve una lista de
textos con los problemas encontrados. Un ejemplo correcto no añade nada.

Los problemas, con estos textos exactos:

- f"origen desconocido: {id}", cuando el origen no está en los originales.
- f"origen reservado: {id}", cuando el origen es del 31 al 40, reservados
  para la prueba final.
- f"categoría distinta a su origen: {id}", cuando la categoría no coincide
  con la del mensaje de origen.
- f"texto vacío o de más de 240 caracteres: {id}", cuando el texto está
  vacío o pasa del límite.
- f"texto repetido: {id}", cuando el texto, normalizado, coincide con otro
  de la lista o con el de un mensaje original. Normalizar: NFKC, minúsculas
  y un solo espacio entre palabras.

Rellena la función donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-datos/practicas/practica_3.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_3_resuelta.py.
"""

ORIGINALES = [
    {"mensaje_id": "1", "categoria": "devolucion",
     "texto": "Quiero devolver las zapatillas Ordesa, me van chicas."},
    {"mensaje_id": "2", "categoria": "envio",
     "texto": "¿Me llegan antes del sábado 10?"},
    {"mensaje_id": "31", "categoria": "producto",
     "texto": "¿Las botas Teide valen para crampones?"},
]

SINTETICOS = [
    {"id": "s001", "origen_id": "1", "categoria": "devolucion",
     "texto": "Las Ordesa me quedan pequeñas; quiero devolverlas."},
    {"id": "s002", "origen_id": "9", "categoria": "devolucion",
     "texto": "¿Cómo tramito una devolución?"},
    {"id": "s003", "origen_id": "31", "categoria": "producto",
     "texto": "¿Sirven las Teide para crampones?"},
    {"id": "s004", "origen_id": "2", "categoria": "garantia",
     "texto": "¿Llega antes del sábado?"},
    {"id": "s005", "origen_id": "1", "categoria": "devolucion",
     "texto": ""},
    {"id": "s006", "origen_id": "1", "categoria": "devolucion",
     "texto": "Quiero devolver las zapatillas Ordesa, me van chicas."},
    {"id": "s007", "origen_id": "2", "categoria": "envio",
     "texto": "x" * 241},
]


def revisar(sinteticos: list[dict], originales: list[dict]) -> list[str]:
    """Lista de problemas de las sintéticas; vacía si todo está bien."""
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
        problemas = revisar(SINTETICOS, ORIGINALES)
        assert len(problemas) == 6, f"Hay {len(problemas)} problemas y deberían ser 6: {problemas}"
        unidos = " | ".join(problemas)
        for pista in ("origen desconocido: s002", "origen reservado: s003",
                      "categoría distinta a su origen: s004",
                      "texto vacío o de más de 240 caracteres: s005",
                      "texto vacío o de más de 240 caracteres: s007",
                      "texto repetido: s006"):
            assert pista in unidos, f"Falta el problema: {pista}"

        limpios = revisar([SINTETICOS[0]], ORIGINALES)
        assert limpios == [], f"Los ejemplos buenos no deberían dar problemas: {limpios}"

        print("Práctica superada: cada defecto encuentra su sitio y los buenos pasan.")
