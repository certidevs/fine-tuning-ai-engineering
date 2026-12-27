"""Código de la lección "Preparar un conjunto de datos".

Comprueba el contrato de cada ejemplo: turnos, categorías, procedencia,
textos repetidos, límite de 240 caracteres, separación de orígenes y huellas
SHA-256 de las entradas y las salidas. Termina con código 0 si todo vale y
con 1 si encuentra problemas.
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

PARTES = ("entrenamiento", "validacion", "prueba")
CATEGORIAS = {"devolucion", "envio", "garantia", "producto", "cobro"}


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def normalizar(texto):
    return " ".join(unicodedata.normalize("NFKC", texto).casefold().split())


def originales():
    with open(DATOS / "mensajes.csv", encoding="utf-8", newline="") as fichero:
        return {str(int(f["mensaje_id"])): f["categoria"]
                for f in csv.DictReader(fichero)}


def leer_parte(nombre, problemas):
    ruta = AQUI / f"{nombre}.jsonl"
    ejemplos = []
    for numero, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(), 1):
        try:
            ejemplos.append(json.loads(linea))
        except json.JSONDecodeError:
            problemas.append(f"{nombre}.jsonl línea {numero}: JSON no válido")
    return ejemplos


def comprobar():
    problemas = []
    manifiesto = json.loads((AQUI / "manifiesto.json").read_text(encoding="utf-8"))
    categorias_origen = originales()
    registros = {parte: leer_parte(parte, problemas) for parte in PARTES}
    origenes_parte = {parte: set() for parte in PARTES}
    textos = {}
    identificadores = set()

    for parte, ejemplos in registros.items():
        for ejemplo in ejemplos:
            identificador = ejemplo.get("id", "sin-id")
            origen = str(ejemplo.get("origen_id", ""))
            if identificador in identificadores:
                problemas.append(f"id repetido: {identificador}")
            identificadores.add(identificador)
            origenes_parte[parte].add(origen)
            prompt = ejemplo.get("prompt")
            completion = ejemplo.get("completion")
            if not isinstance(prompt, list) or len(prompt) != 2:
                problemas.append(f"{identificador}: prompt debe tener dos turnos")
                continue
            if (prompt[0].get("role") != "system" or
                    prompt[1].get("role") != "user"):
                problemas.append(f"{identificador}: turnos prompt incorrectos")
                continue
            texto = prompt[1].get("content", "")
            if not isinstance(texto, str) or not texto.strip():
                problemas.append(f"{identificador}: mensaje vacío")
                continue
            if len(texto) > 240:
                problemas.append(f"{identificador}: supera el máximo 240 caracteres")
            if not isinstance(completion, list) or len(completion) != 1:
                problemas.append(f"{identificador}: completion debe tener un turno")
                continue
            respuesta = completion[0]
            categoria = respuesta.get("content")
            if respuesta.get("role") != "assistant" or categoria not in CATEGORIAS:
                problemas.append(f"{identificador}: categoría no permitida {categoria!r}")
            if origen not in categorias_origen:
                problemas.append(f"{identificador}: origen desconocido {origen}")
            elif categoria in CATEGORIAS and categorias_origen[origen] != categoria:
                problemas.append(f"{identificador}: etiqueta distinta de su origen {origen}")
            if parte == "prueba" and int(origen or 0) <= 30:
                problemas.append(f"{identificador}: origen de trabajo en prueba")
            if parte != "prueba" and int(origen or 0) > 30:
                problemas.append(f"{identificador}: origen reservado usado en {parte}")
            clave = normalizar(texto)
            if clave in textos:
                problemas.append(
                    f"texto repetido entre {textos[clave]} y {parte}: {identificador}"
                )
            else:
                textos[clave] = parte

    compartidos = origenes_parte["entrenamiento"] & origenes_parte["validacion"]
    for origen in sorted(compartidos, key=lambda valor: int(valor or 0)):
        problemas.append(f"origen {origen} aparece en varias partes")
    ids_prueba = {origen for origen in origenes_parte["prueba"]}
    esperados = {str(numero) for numero in range(31, 41)}
    if ids_prueba != esperados:
        problemas.append("prueba debe contener una vez cada origen del 31 al 40")

    recuentos = {parte: len(registros[parte]) for parte in PARTES}
    if recuentos != manifiesto.get("recuentos"):
        problemas.append("los recuentos no coinciden con manifiesto.json")
    for ruta, huella in manifiesto.get("entradas", {}).items():
        if not (AQUI / ruta).exists() or sha256(AQUI / ruta) != huella:
            problemas.append(f"cambió la entrada: {ruta}")
    for ruta, huella in manifiesto.get("salidas", {}).items():
        if not (AQUI / ruta).exists() or sha256(AQUI / ruta) != huella:
            problemas.append(f"cambió la salida: {ruta}")
    if problemas:
        for problema in problemas:
            print("ERROR:", problema)
        return 1
    print(f"Conjunto válido: {sum(recuentos.values())} ejemplos, sin repetidos ni orígenes compartidos")
    return 0


if __name__ == "__main__":
    raise SystemExit(comprobar())
