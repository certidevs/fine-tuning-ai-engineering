"""Práctica 2 resuelta: la lista de comprobación antes de publicar.

    uv run python 06-despliegue/practicas/soluciones/practica_2_resuelta.py
"""

from datetime import date

CAMPOS = ("modelo_base", "datos", "lora", "entrenamiento", "licencia")


def faltan(ficha: dict, campos=CAMPOS) -> list:
    """Los campos de la ficha que no están."""
    return [campo for campo in campos if campo not in ficha]


def huellas_iguales(guardadas: dict, actuales: dict) -> bool:
    """Si las huellas guardadas coinciden con las de ahora."""
    if not guardadas:
        raise ValueError("sin huellas")
    return all(actuales.get(nombre) == valor for nombre, valor in guardadas.items())


def revisar(publicado: str, proxima: str) -> bool:
    """Si la fecha de revisión es la que toca."""
    dias = (date.fromisoformat(proxima) - date.fromisoformat(publicado)).days
    return 0 < dias <= 90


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
    assert huellas_iguales(guardadas, faltan_huellas) is False
    try:
        huellas_iguales({}, iguales)
    except ValueError as error:
        assert "sin huellas" in str(error), str(error)
    else:
        raise AssertionError("huellas_iguales() sin huellas guardadas no ha fallado")

    assert revisar("2026-01-02", "2026-02-02") is True
    assert revisar("2026-01-02", "2026-04-02") is True
    assert revisar("2026-01-02", "2026-04-03") is False
    assert revisar("2026-01-02", "2026-01-02") is False
    assert revisar("2026-01-02", "2025-12-01") is False

    assert isinstance(date.fromisoformat("2026-01-02"), date)

    print("Práctica superada: la ficha, las huellas y la fecha se comprueban.")


if __name__ == "__main__":
    main()