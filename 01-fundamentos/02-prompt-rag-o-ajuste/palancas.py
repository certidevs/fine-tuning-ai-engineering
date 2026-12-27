"""Código de la lección "Prompt, recuperación o ajuste fino: cómo decidir".

Mide una cosa cada vez con Qwen3.5-0.8B en local, sin clave ni gasto de API:

    uv run python palancas.py politica       # el documento cambia la respuesta
    uv run python palancas.py sin-ejemplos    # clasificador sin ejemplos
    uv run python palancas.py con-ejemplos    # clasificador con cinco ejemplos

Descarga el modelo (varios GB) y ejecuta en CPU: es gratis, pero tarda. El
flujo de GitHub no lo ejecuta; solo comprueba que compila.
"""

import csv
import logging
import sys
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import logging as tlog

tlog.disable_progress_bar()
tlog.set_verbosity_error()
logging.getLogger("transformers").setLevel(logging.ERROR)

AQUI = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"

MODELO = "Qwen/Qwen3.5-0.8B"
torch.set_num_threads(4)
tokenizador = AutoTokenizer.from_pretrained(MODELO)
modelo = AutoModelForCausalLM.from_pretrained(
    MODELO, dtype=torch.float32
).to("cpu")
modelo.eval()

with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
    mensajes = list(csv.DictReader(fichero))
politica = (DATOS / "politicas" / "devoluciones.md").read_text(encoding="utf-8")
etiquetas = ["devolucion", "envio", "garantia", "producto", "cobro"]
prueba = mensajes[30:]


def generar(conversaciones, max_tokens):
    tokenizador.padding_side = "left"
    if tokenizador.pad_token_id is None:
        tokenizador.pad_token = tokenizador.eos_token
    entrada = tokenizador.apply_chat_template(
        conversaciones, tokenize=True, add_generation_prompt=True,
        enable_thinking=False, return_dict=True, return_tensors="pt", padding=True,
    )
    with torch.inference_mode():
        salida = modelo.generate(
            **entrada, max_new_tokens=max_tokens, do_sample=False,
            pad_token_id=tokenizador.pad_token_id,
            eos_token_id=tokenizador.eos_token_id,
        )
    ancho = entrada["input_ids"].shape[1]
    tokens = entrada["attention_mask"].sum(dim=1).tolist()
    textos = [
        tokenizador.decode(fila[ancho:], skip_special_tokens=True).strip()
        for fila in salida
    ]
    return textos, tokens


def probar_politica():
    consulta = mensajes[24]["texto"]
    base = (
        "Responde como atención al cliente de Brújula. Sé breve, no inventes "
        "normas y explica qué condición de la política se aplica."
    )
    for nombre, sistema in [
        ("Sin documento", base),
        ("Con documento", base + "\n\nPOLÍTICA VIGENTE:\n" + politica),
    ]:
        textos, tokens = generar(
            [[{"role": "system", "content": sistema},
              {"role": "user", "content": consulta}]], 90
        )
        print(f"=== {nombre} ({tokens[0]} tokens) ===")
        print(textos[0].replace("\n", " "))


def probar_clasificador(con_ejemplos):
    sistema = (
        "Clasifica mensajes de clientes de Brújula. Elige exactamente una de "
        f"estas categorías: {', '.join(etiquetas)}. Devuelve solo la categoría, "
        "sin explicación."
    )
    if con_ejemplos:
        ejemplos = [
            next(f for f in mensajes[:30] if f["categoria"] == e)
            for e in etiquetas
        ]
        bloque = "\n".join(
            f"Mensaje: {f['texto']}\nCategoría: {f['categoria']}"
            for f in ejemplos
        )
        sistema = sistema + "\nEjemplos:\n" + bloque
    conversaciones = [
        [{"role": "system", "content": sistema},
         {"role": "user", "content": fila["texto"]}]
        for fila in prueba
    ]
    textos, tokens = generar(conversaciones, 12)
    aciertos = sum(
        texto.strip().lower() == fila["categoria"]
        for texto, fila in zip(textos, prueba, strict=True)
    )
    titulo = "5 ejemplos" if con_ejemplos else "0 ejemplos"
    print(f"{titulo} | {min(tokens)}-{max(tokens)} tokens | aciertos: {aciertos}/10")
    for fila, texto in zip(prueba, textos, strict=True):
        print(
            f"  {fila['mensaje_id']:>2} esperada={fila['categoria']:<10}"
            f" salida={texto[:24]}"
        )


if len(sys.argv) < 2:
    sys.exit("Uso: python palancas.py politica|sin-ejemplos|con-ejemplos")
modo = sys.argv[1]
if modo == "politica":
    probar_politica()
elif modo == "sin-ejemplos":
    probar_clasificador(False)
elif modo == "con-ejemplos":
    probar_clasificador(True)