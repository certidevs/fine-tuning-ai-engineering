"""Código de la lección "Destilar un modelo grande en uno pequeño": el profesor escribe las respuestas.

Pide a gpt-6-luna la categoría de doscientas variantes sintéticas, tres veces
cada una, y se queda solo con las que contestan igual las tres veces y son una
categoría válida. Guarda dos ficheros: `destilado.jsonl`, con las respuestas del
profesor, y `personas.jsonl`, con las de la persona que etiquetó el original.
Después lista en qué se discrepa.

    uv run python profesor.py

Llama a la API y gasta saldo: seiscientas llamadas cortas, en el orden de décimas
de dólar. Copia .env.example como .env y pon tu clave. El flujo de GitHub no lo
ejecuta; comprueba que compila.
"""

import json
import random
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
cliente = OpenAI()

AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"

CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
INSTRUCCION = """Clasifica mensajes de clientes de Brújula,
una tienda de material de montaña.
Responde solo con una categoría, en minúsculas y sin tildes:
devolucion: cambiar de talla o devolver un artículo, o un artículo equivocado.
envio: plazos, seguimiento, dirección, anulación del envío o paquete incompleto.
garantia: un producto roto, que falla o que no funciona.
producto: dudas sobre un artículo antes de comprarlo y precios para grupos.
cobro: cargos, facturas, importes cobrados y dinero de pedidos anulados."""


def leer(ruta):
    with open(ruta, encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero if linea.strip()]


def texto(fila):
    return fila["prompt"][1]["content"]


def etiqueta(fila):
    return fila["completion"][0]["content"]


def preguntar(fila):
    respuesta = cliente.responses.create(
        model="gpt-6-luna",
        instructions=INSTRUCCION,
        input=texto(fila),
        reasoning={"effort": "none"},
    )
    return respuesta.output_text.strip()


def preguntar_todos(filas):
    with ThreadPoolExecutor(max_workers=8) as hilos:
        return list(hilos.map(preguntar, filas))


def guardar(ruta, parejas):
    with open(ruta, "w", encoding="utf-8") as fichero:
        for fila, categoria in parejas:
            respuesta = [{"role": "assistant", "content": categoria}]
            linea = json.dumps({**fila, "completion": respuesta}, ensure_ascii=False)
            fichero.write(linea + "\n")


if __name__ == "__main__":
    # las variantes llevan un id que empieza por s; los mensajes reales, no
    variantes = [f for f in leer(CONJUNTO / "entrenamiento.jsonl")
                 if f["id"].startswith("s")]
    muestra = random.Random(7).sample(variantes, 200)
    pasadas = [preguntar_todos(muestra) for _ in range(3)]

    seguras = []
    for fila, tres in zip(muestra, zip(*pasadas)):
        if len(set(tres)) == 1 and tres[0] in CATEGORIAS:
            seguras.append((fila, tres[0]))
        else:
            print(f"Descartado ({', '.join(tres)}): {texto(fila)}\n")

    guardar(AQUI / "destilado.jsonl", seguras)
    guardar(AQUI / "personas.jsonl", [(f, etiqueta(f)) for f, _ in seguras])

    distintas = [(f, c) for f, c in seguras if c != etiqueta(f)]
    print(f"Iguales las tres veces: {len(seguras)} de {len(muestra)}")
    print(f"Distintas de la etiqueta de persona: {len(distintas)}")
    for fila, categoria in distintas:
        print(f"- profesor: {categoria}, persona: {etiqueta(fila)}")
        print(f"  {texto(fila)}")
