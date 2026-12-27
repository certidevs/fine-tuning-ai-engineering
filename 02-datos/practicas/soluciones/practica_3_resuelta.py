"""Práctica 3 resuelta: audita las sintéticas contra su origen.

Las mismas funciones y comprobaciones que practica_3.py, con la función hecha.

    uv run python 02-datos/practicas/soluciones/practica_3_resuelta.py
"""

import unicodedata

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


def normalizar(texto: str) -> str:
    return " ".join(unicodedata.normalize("NFKC", texto).casefold().split())


def revisar(sinteticos: list[dict], originales: list[dict]) -> list[str]:
    por_origen = {fila["mensaje_id"]: fila for fila in originales}
    textos_vistos = {normalizar(fila["texto"]): fila["mensaje_id"]
                     for fila in originales}
    problemas = []
    for fila in sinteticos:
        identificador = fila["id"]
        origen = por_origen.get(fila["origen_id"])
        if origen is None:
            problemas.append(f"origen desconocido: {identificador}")
            continue
        if int(fila["origen_id"]) > 30:
            problemas.append(f"origen reservado: {identificador}")
        if fila["categoria"] != origen["categoria"]:
            problemas.append(f"categoría distinta a su origen: {identificador}")
        texto = fila["texto"].strip()
        if not texto or len(texto) > 240:
            problemas.append(f"texto vacío o de más de 240 caracteres: {identificador}")
            continue
        clave = normalizar(texto)
        if clave in textos_vistos:
            problemas.append(f"texto repetido: {identificador}")
        else:
            textos_vistos[clave] = identificador
    return problemas


if __name__ == "__main__":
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