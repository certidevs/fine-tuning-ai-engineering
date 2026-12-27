"""Código de la lección "Limpieza, equilibrio y fugas entre entrenamiento y prueba".

Mide fugas de origen, ruido de etiquetas y clases desiguales con un
clasificador diagnóstico de un vecino más próximo. Lee datos/mensajes.csv y
datos/generados/sinteticos.csv.

    uv run python auditar_calidad.py --pares
    uv run python auditar_calidad.py --particiones
    uv run python auditar_calidad.py --ruido
    uv run python auditar_calidad.py --equilibrio

Descarga un modelo de embeddings de unos cientos de MB la primera vez: no es
gratis en tiempo, pero no gasta API. El flujo de GitHub no lo ejecuta; las
pruebas comprueban su lógica y que compila.
"""

import argparse
import csv
import hashlib
import os

os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

import numpy as np
from huggingface_hub.utils import logging as hub_logging
from sentence_transformers import SentenceTransformer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import NearestNeighbors
from transformers import logging as transformers_logging
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"
GENERADOS = DATOS / "generados"

CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def cargar():
    ejemplos = []
    with open(DATOS / "mensajes.csv", encoding="utf-8", newline="") as fichero:
        for fila in csv.DictReader(fichero):
            if int(fila["mensaje_id"]) <= 30:
                ejemplos.append({"origen": fila["mensaje_id"],
                                 "categoria": fila["categoria"],
                                 "texto": fila["texto"]})
    with open(GENERADOS / "sinteticos.csv", encoding="utf-8", newline="") as fichero:
        ejemplos.extend({"origen": fila["origen_id"],
                         "categoria": fila["categoria"],
                         "texto": fila["texto"]}
                        for fila in csv.DictReader(fichero))
    return ejemplos


def origenes_validacion(ejemplos):
    elegidos = []
    for categoria in CATEGORIAS:
        grupos = {}
        for ejemplo in ejemplos:
            if ejemplo["categoria"] == categoria:
                grupos.setdefault(ejemplo["origen"], 0)
                grupos[ejemplo["origen"]] += 1
        elegido = min(grupos, key=lambda origen: (
            grupos[origen], hashlib.sha256(f"validacion:{origen}".encode()).hexdigest()
        ))
        elegidos.append(elegido)
    return set(elegidos)


def dividir(ejemplos):
    validos = origenes_validacion(ejemplos)
    entrenamiento = [i for i, fila in enumerate(ejemplos)
                     if fila["origen"] not in validos]
    validacion = [i for i, fila in enumerate(ejemplos)
                  if fila["origen"] in validos]
    return entrenamiento, validacion


def predecir(vectores, etiquetas, entrenamiento, validacion):
    vecino = NearestNeighbors(n_neighbors=1, metric="cosine")
    vecino.fit(vectores[entrenamiento])
    cercanos = vecino.kneighbors(vectores[validacion], return_distance=False)[:, 0]
    predichas = [etiquetas[entrenamiento[i]] for i in cercanos]
    reales = [etiquetas[i] for i in validacion]
    return reales, predichas


def medir(vectores, etiquetas, entrenamiento, validacion):
    reales, predichas = predecir(vectores, etiquetas, entrenamiento, validacion)
    acierto_total = float(np.mean(np.array(predichas) == np.array(reales)))
    por_categoria = {}
    for categoria in CATEGORIAS:
        indices = [i for i, real in enumerate(reales) if real == categoria]
        por_categoria[categoria] = float(np.mean([
            predichas[i] == categoria for i in indices
        ]))
    return acierto_total, por_categoria


def mostrar_categorias(puntuaciones):
    for categoria in CATEGORIAS:
        print(f"  {categoria}: {puntuaciones[categoria]:.3f}")


def preparar():
    hub_logging.set_verbosity_error()
    transformers_logging.set_verbosity_error()
    ejemplos = cargar()
    modelo = SentenceTransformer(MODELO, device="cpu")
    vectores = modelo.encode([f["texto"] for f in ejemplos],
                             normalize_embeddings=True, show_progress_bar=False)
    etiquetas = [fila["categoria"] for fila in ejemplos]
    return ejemplos, vectores, etiquetas


def pares(ejemplos, vectores):
    mejor = (-1.0, "", "")
    for categoria in CATEGORIAS:
        indices = [i for i, fila in enumerate(ejemplos)
                   if fila["categoria"] == categoria]
        similitudes = np.matmul(vectores[indices], vectores[indices].T)
        np.fill_diagonal(similitudes, -1.0)
        fila, columna = np.unravel_index(int(np.argmax(similitudes)), similitudes.shape)
        if similitudes[fila, columna] > mejor[0]:
            mejor = (float(similitudes[fila, columna]), categoria,
                     f"{ejemplos[indices[fila]]['texto']} | "
                     f"{ejemplos[indices[columna]]['texto']}")
    print(f"Coseno máximo: {mejor[0]:.4f} [{mejor[1]}]")
    print(mejor[2])


def particiones(ejemplos, vectores, etiquetas):
    indices = np.arange(len(ejemplos))
    ent, val = train_test_split(indices, test_size=0.2, random_state=41,
                                stratify=etiquetas)
    compartidos = {ejemplos[i]["origen"] for i in ent} & {
        ejemplos[i]["origen"] for i in val}
    puntuacion, categorias = medir(vectores, etiquetas, ent, val)
    print(f"partición aleatoria por fila: {puntuacion:.3f}, "
          f"orígenes compartidos: {len(compartidos)}")
    mostrar_categorias(categorias)
    ent, val = dividir(ejemplos)
    puntuacion, categorias = medir(vectores, etiquetas, ent, val)
    print(f"separación por origen: {puntuacion:.3f}, orígenes compartidos: 0")
    mostrar_categorias(categorias)


def ruido(ejemplos, vectores, etiquetas):
    ent, val = dividir(ejemplos)
    cambiadas = etiquetas.copy()
    rng = np.random.default_rng(41)
    posiciones = rng.choice(ent, size=round(len(ent) * 0.1), replace=False)
    for indice in posiciones:
        categoria = cambiadas[indice]
        cambiadas[indice] = CATEGORIAS[(CATEGORIAS.index(categoria) + 1) % 5]
    resultado, categorias = medir(vectores, cambiadas, ent, val)
    print(f"10 % de etiquetas cambiadas: {resultado:.3f} "
          f"({len(posiciones)}/{len(ent)})")
    mostrar_categorias(categorias)


def equilibrio(ejemplos, vectores, etiquetas):
    ent, val = dividir(ejemplos)
    rng = np.random.default_rng(41)
    por_categoria = {c: [i for i in ent if etiquetas[i] == c] for c in CATEGORIAS}
    desiguales = []
    iguales = []
    for categoria in CATEGORIAS:
        cantidad = 35 if categoria == "devolucion" else 10
        desiguales.extend(rng.choice(por_categoria[categoria], cantidad, replace=False))
        iguales.extend(rng.choice(por_categoria[categoria], 15, replace=False))
    resultado, categorias = medir(vectores, etiquetas, desiguales, val)
    print(f"entrenamiento desigual (75): {resultado:.3f}")
    mostrar_categorias(categorias)
    resultado, categorias = medir(vectores, etiquetas, iguales, val)
    print(f"entrenamiento equilibrado (75): {resultado:.3f}")
    mostrar_categorias(categorias)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pares", action="store_true")
    parser.add_argument("--particiones", action="store_true")
    parser.add_argument("--ruido", action="store_true")
    parser.add_argument("--equilibrio", action="store_true")
    modo = parser.parse_args()
    ejemplos, vectores, etiquetas = preparar()
    if modo.pares:
        pares(ejemplos, vectores)
    elif modo.particiones:
        particiones(ejemplos, vectores, etiquetas)
    elif modo.ruido:
        ruido(ejemplos, vectores, etiquetas)
    elif modo.equilibrio:
        equilibrio(ejemplos, vectores, etiquetas)
    else:
        parser.error("elige --pares, --particiones, --ruido o --equilibrio")


if __name__ == "__main__":
    main()