"""Código de la lección "Preparar un conjunto de datos".

Convierte los 40 mensajes originales y las 360 variantes a JSONL
conversacional, separa las tres partes por origen y guarda un manifiesto con
huellas SHA-256 y una ficha reproducible.

    uv run python preparar.py             # prepara el conjunto
    uv run python preparar.py --resumen   # recuentos del manifiesto guardado
"""

import csv
import hashlib
import json
import sys
import unicodedata
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"
GENERADOS = DATOS / "generados"

CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
PARTES = ("entrenamiento", "validacion", "prueba")
SISTEMA = (
    "Clasifica el mensaje de cliente de Brújula. Devuelve solo una categoría: "
    "devolucion, envio, garantia, producto o cobro."
)


def nombre_parte(parte):
    return "validación" if parte == "validacion" else parte


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def normalizar(texto):
    return " ".join(unicodedata.normalize("NFKC", texto).casefold().split())


def leer_csv(ruta):
    with open(ruta, encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def registro(identificador, origen, categoria, texto):
    return {
        "id": identificador,
        "origen_id": origen,
        "prompt": [
            {"role": "system", "content": SISTEMA},
            {"role": "user", "content": texto},
        ],
        "completion": [{"role": "assistant", "content": categoria}],
    }


def elegir_validacion(ejemplos):
    grupos = Counter(e["origen_id"] for e in ejemplos)
    origenes = {}
    for ejemplo in ejemplos:
        categoria = ejemplo["completion"][0]["content"]
        origenes.setdefault(ejemplo["origen_id"], categoria)
    elegidos = set()
    for categoria in CATEGORIAS:
        candidatos = [origen for origen, clase in origenes.items()
                      if clase == categoria]
        elegido = min(candidatos, key=lambda origen: (
            grupos[origen], hashlib.sha256(
                f"validacion:{origen}".encode("utf-8")
            ).hexdigest()
        ))
        elegidos.add(elegido)
    return elegidos


def escribir_jsonl(ruta, ejemplos):
    with open(ruta, "w", encoding="utf-8", newline="") as fichero:
        for ejemplo in ejemplos:
            fichero.write(json.dumps(ejemplo, ensure_ascii=False) + "\n")


def resumen():
    manifiesto = json.loads((AQUI / "manifiesto.json").read_text(encoding="utf-8"))
    for parte in PARTES:
        print(f"{nombre_parte(parte)}: {manifiesto['recuentos'][parte]}")
    print(f"Total final: {sum(manifiesto['recuentos'].values())} ejemplos")
    print("Orígenes de validación:", ", ".join(manifiesto["origenes_validacion"]))


def main():
    if sys.argv[1:] == ["--resumen"]:
        resumen()
        return
    if sys.argv[1:]:
        raise SystemExit("Uso: python preparar.py [--resumen]")

    originales = leer_csv(DATOS / "mensajes.csv")
    seleccion = leer_csv(GENERADOS / "sinteticos.csv")
    revision = json.loads((GENERADOS / "revision_muestra.json").read_text(encoding="utf-8"))
    if len(originales) != 40:
        raise ValueError(f"Se esperaban 40 mensajes originales, hay {len(originales)}")
    if len(seleccion) != 360:
        raise ValueError(f"Se esperaban 360 variantes seleccionadas, hay {len(seleccion)}")
    por_origen = {str(int(f["mensaje_id"])): f for f in originales}
    ejemplos = []
    vistos = {}
    for fila in originales:
        origen = str(int(fila["mensaje_id"]))
        categoria = fila["categoria"]
        texto = fila["texto"].strip()
        if categoria not in CATEGORIAS or not texto or len(texto) > 240:
            raise ValueError(f"Mensaje original no válido: {origen}")
        if int(origen) > 30:
            continue
        clave = normalizar(texto)
        if clave in vistos:
            raise ValueError(f"Texto original repetido: {vistos[clave]} y {origen}")
        vistos[clave] = origen
        ejemplos.append(registro(f"original-{int(origen):03d}", origen,
                                 categoria, texto))
    for fila in seleccion:
        origen = str(int(fila["origen_id"]))
        if origen not in por_origen or int(origen) > 30:
            raise ValueError(f"Origen sintético desconocido o reservado: {origen}")
        if fila["categoria"] != por_origen[origen]["categoria"]:
            raise ValueError(f"Etiqueta sintética distinta de su origen: {origen}")
        texto = fila["texto"].strip()
        clave = normalizar(texto)
        if not texto or len(texto) > 240 or clave in vistos:
            raise ValueError(f"Texto sintético vacío, largo o repetido: {fila['id']}")
        vistos[clave] = origen
        ejemplos.append(registro(fila["id"], origen, fila["categoria"], texto))

    validacion = elegir_validacion(ejemplos)
    partes = {nombre: [] for nombre in PARTES}
    for ejemplo in ejemplos:
        destino = "validacion" if ejemplo["origen_id"] in validacion else "entrenamiento"
        partes[destino].append(ejemplo)
    for fila in originales:
        if int(fila["mensaje_id"]) > 30:
            origen = str(int(fila["mensaje_id"]))
            partes["prueba"].append(registro(
                f"prueba-{int(origen):03d}", origen, fila["categoria"], fila["texto"].strip()
            ))

    for parte in PARTES:
        escribir_jsonl(AQUI / f"{parte}.jsonl", partes[parte])
    recuentos = {nombre: len(partes[nombre]) for nombre in PARTES}
    resumen_ficha = (
        "# Ficha del conjunto\n\n"
        "Origen: 40 mensajes originales etiquetados\n\n"
        "Variantes seleccionadas: 360\n\n"
        f"Total final: {sum(recuentos.values())} ejemplos\n\n"
        + "Reparto: " + ", ".join(
            f"{nombre_parte(p)} {recuentos[p]}" for p in PARTES
        ) + "\n\n"
        + "Revisión humana: pendiente. No consta una revisión registrada.\n\n"
        + "Pendiente: revisar las etiquetas y añadir más mensajes reales antes de estimar el uso fuera de esta muestra.\n"
    )
    (AQUI / "ficha_conjunto.md").write_text(resumen_ficha, encoding="utf-8")
    manifiesto = {
        "categorias": list(CATEGORIAS),
        "recuentos": recuentos,
        "origenes_validacion": sorted(validacion, key=int),
        "revision_humana": bool(revision.get("revision_humana")),
        "entradas": {
            "../../datos/mensajes.csv": sha256(DATOS / "mensajes.csv"),
            "../../datos/generados/sinteticos.csv": sha256(GENERADOS / "sinteticos.csv"),
            "../../datos/generados/revision_muestra.json": sha256(GENERADOS / "revision_muestra.json"),
        },
        "salidas": {
            **{f"{p}.jsonl": sha256(AQUI / f"{p}.jsonl") for p in PARTES},
            "ficha_conjunto.md": sha256(AQUI / "ficha_conjunto.md"),
        },
    }
    (AQUI / "manifiesto.json").write_text(
        json.dumps(manifiesto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    for parte in PARTES:
        print(f"{nombre_parte(parte)}: {recuentos[parte]}")
    print(f"Total final: {sum(recuentos.values())} ejemplos")


if __name__ == "__main__":
    main()
