"""Código de la lección "De dónde salen los ejemplos: registros, personas expertas y datos sintéticos".

Quita redundancia de las candidatas con embeddings de un modelo multilingüe
pequeño y conserva 72 mensajes por categoría. Lee variantes_candidatas.jsonl
(si no existe, usa las candidatas de datos/generados/) y escribe
sinteticos.csv junto a este fichero.

    uv run python seleccionar_sinteticos.py

Descarga un modelo de embeddings de unos cientos de MB la primera vez: no es
gratis en tiempo, pero no gasta API. El flujo de GitHub no lo ejecuta; las
pruebas comprueban su lógica y que compila.
"""

import csv
import json
import os
import unicodedata

os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

import numpy as np
from huggingface_hub.utils import logging as hub_logging
from sentence_transformers import SentenceTransformer
from transformers import logging as transformers_logging
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"

CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def cargar():
    ruta = AQUI / "variantes_candidatas.jsonl"
    if not ruta.exists():
        ruta = DATOS / "generados" / "variantes_candidatas.jsonl"
    with open(ruta, encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero if linea.strip()]


def normalizar(texto):
    return " ".join(unicodedata.normalize("NFKC", texto).casefold().split())


def elegir_indices(similitudes, cantidad):
    primero = int(np.argmin(similitudes.mean(axis=1)))
    elegidos = [primero]
    restantes = set(range(len(similitudes))) - {primero}
    while len(elegidos) < cantidad:
        candidatos = sorted(restantes)
        parecidos = similitudes[np.ix_(candidatos, elegidos)].max(axis=1)
        elegido = candidatos[int(np.argmin(parecidos))]
        elegidos.append(elegido)
        restantes.remove(elegido)
    return elegidos


def main():
    hub_logging.set_verbosity_error()
    transformers_logging.set_verbosity_error()
    candidatas = cargar()
    with open(DATOS / "mensajes.csv", encoding="utf-8", newline="") as fichero:
        originales = [fila for fila in csv.DictReader(fichero)
                      if int(fila["mensaje_id"]) <= 30]
    textos_originales = {normalizar(fila["texto"]) for fila in originales}
    filas = []
    vistos = {}
    descartadas = 0
    for fila in candidatas:
        clave = normalizar(fila["texto"])
        if not clave or clave in textos_originales:
            descartadas += 1
            continue
        if clave in vistos:
            if vistos[clave] != fila["categoria"]:
                raise ValueError("Un mismo texto tiene dos categorías. Revisa las candidatas")
            descartadas += 1
            continue
        vistos[clave] = fila["categoria"]
        filas.append(fila)
    modelo = SentenceTransformer(MODELO, device="cpu")
    textos = [fila["texto"] for fila in filas]
    vectores = modelo.encode(textos, normalize_embeddings=True,
                             show_progress_bar=False)
    elegidos = []
    pareja = (-1.0, "", "")
    for categoria in CATEGORIAS:
        indices = [i for i, fila in enumerate(filas)
                   if fila["categoria"] == categoria]
        if len(indices) < 72:
            raise ValueError(
                f"Quedan {len(indices)} textos distintos de {categoria}. Hacen falta 72"
            )
        similares = np.matmul(vectores[indices], vectores[indices].T)
        np.fill_diagonal(similares, -1.0)
        par = np.unravel_index(int(np.argmax(similares)), similares.shape)
        if similares[par] > pareja[0]:
            pareja = (float(similares[par]), categoria,
                      f"{filas[indices[par[0]]]['texto']} | "
                      f"{filas[indices[par[1]]]['texto']}")
        elegidos.extend(indices[i] for i in elegir_indices(similares, 72))
    seleccion = [filas[i] for i in sorted(elegidos)]
    with open(AQUI / "sinteticos.csv", "w", encoding="utf-8", newline="") as fichero:
        campos = ("id", "origen_id", "categoria", "texto")
        escritor = csv.DictWriter(fichero, fieldnames=campos)
        escritor.writeheader()
        for indice, fila in enumerate(seleccion, start=1):
            escritor.writerow({"id": f"s{indice:03d}", **fila})
    print(f"Candidatas: {len(candidatas)}, distintas: {len(filas)}, "
          f"seleccionadas: {len(seleccion)}")
    print(f"Textos repetidos o iguales al origen descartados: {descartadas}")
    print(f"Par más cercano: {pareja[0]:.4f} [{pareja[1]}]")
    for categoria in CATEGORIAS:
        total = sum(fila["categoria"] == categoria for fila in seleccion)
        print(f"{categoria}: {total} sintéticas")


if __name__ == "__main__":
    main()