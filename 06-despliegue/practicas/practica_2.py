"""Práctica 2: la lista de comprobación antes de publicar.

La lección pasó seis puntos y sacó un veredicto. Aquí se escriben las tres
comprobaciones que se pueden hacer sin modelo: los campos de la ficha, las
huellas de los datos y la fecha de la próxima revisión.

Escribe `faltan(ficha, campos)`, la lista de los campos que no están en la
ficha, en el orden en que los pasaron. Con la ficha vacía salen todos.

Escribe `huellas_iguales(guardadas, actuales)`, True si todos los valores de
`guardadas` coinciden con los de `actuales` para la misma clave. Con
`guardadas` vacía levanta `ValueError` con "sin huellas". Una clave que está en
`guardadas` y no en `actuales` no coincide.

Escribe `revisar(publicado, proxima)`, True si la revisión cae más de un día
después de la publicación y como mucho noventa días después. Las fechas son
cadenas ISO y se comparan con `date.fromisoformat`.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 06-despliegue/practicas/practica_2.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_2_resuelta.py.
"""

from datetime import date

CAMPOS = ("modelo_base", "datos", "lora", "entrenamiento", "licencia")


def faltan(ficha: dict, campos=CAMPOS) -> list:
    """Los campos de la ficha que no están."""
    raise NotImplementedError


def huellas_iguales(guardadas: dict, actuales: dict) -> bool:
    """Si las huellas guardadas coinciden con las de ahora."""
    raise NotImplementedError


def revisar(publicado: str, proxima: str) -> bool:
    """Si la fecha de revisión es la que toca."""
    raise NotImplementedError


def main():
    completa = {"modelo_base": "modelo", "datos": {}, "lora": {},
                "entrenamiento": {}, "licencia": "Apache-2.0"}
    assert faltan(completa) == [], f"La ficha completa no debe faltar nada: {faltan(completa)}"
    incompleta = {"modelo_base": "modelo", "datos": {}, "lora": {},
                  "entrenamiento": {}}
    assert faltan(incompleta) == ["licencia"], f"Faltaba {faltan(incompleta)}"
    vacia = {}
    assert faltan(vacia) == list(CAMPOS), "Con la ficha vacía faltan todas las claves"

    guardadas = {"entrenamiento.jsonl": "abc", "prueba.jsonl": "def"}
    iguales = {"entrenamiento.jsonl": "abc", "prueba.jsonl": "def",
               "validacion.jsonl": "ghi"}
    assert huellas_iguales(guardadas, iguales) is True
    rotas = dict(iguales, **{"prueba.jsonl": "xyz"})
    assert huellas_iguales(guardadas, rotas) is False, "Un hash distinto no coincide"
    faltan_huellas = {"entrenamiento.jsonl": "abc"}
    assert huellas_iguales(guardadas, faltan_huellas) is False, (
        "Una huella que ya no está no puede contar como igual"
    )
    try:
        huellas_iguales({}, iguales)
    except ValueError as error:
        assert "sin huellas" in str(error), str(error)
    else:
        raise AssertionError("huellas_iguales() sin huellas guardadas no ha fallado")

    assert revisar("2026-01-02", "2026-02-02") is True, "Un mes después: toca"
    assert revisar("2026-01-02", "2026-04-02") is True, "Noventa días: toca"
    assert revisar("2026-01-02", "2026-04-03") is False, "Noventa y uno: no toca"
    assert revisar("2026-01-02", "2026-01-02") is False, "El mismo día: no toca"
    assert revisar("2026-01-02", "2025-12-01") is False, "Una fecha hacia atrás: no toca"

    # Las fechas se leen con date.fromisoformat, no con cadenas.
    assert isinstance(date.fromisoformat("2026-01-02"), date)

    print("Práctica superada: la ficha, las huellas y la fecha se comprueban.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
