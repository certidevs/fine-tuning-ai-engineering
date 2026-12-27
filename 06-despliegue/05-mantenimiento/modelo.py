"""Código de la lección "Reentrenar: cuándo y con qué datos". Lo que comparten los demás programas.

Reúne las cuatro cosas que usan `vigilar.py`, `instruccion.py` y `comparar.py`:
leer un JSONL, leer un CSV de mensajes con su categoría, cargar un adaptador y
devolver los fallos de una lista de mensajes.

No se ejecuta solo: lo importan los otros tres. Descarga el modelo al cargarse,
así que el flujo de GitHub no lo ejecuta; comprueba que compila.
"""

import csv
import json
from pathlib import Path

import torch
from huggingface_hub.utils import logging as avisos_hub
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import logging

avisos_hub.set_verbosity_error()
logging.set_verbosity_error()
logging.disable_progress_bar()
torch.set_num_threads(6)

AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
# El adaptador que entrena la lección 04 del módulo 03: el que usa el curso.
ADAPTADOR = AQUI.parents[1] / "03-lora" / "04-primer-ajuste" / "salida" / "ajuste-v1"
NOMBRE = "Qwen/Qwen3.5-0.8B"
SISTEMA = (
    "Clasifica el mensaje de cliente de Brújula. Devuelve solo una categoría: "
    "devolucion, envio, garantia, producto o cobro.")
tokenizador = AutoTokenizer.from_pretrained(NOMBRE)


def leer_jsonl(ruta):
    with open(ruta, encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero if linea.strip()]


def leer_csv(ruta):
    with open(ruta, encoding="utf-8", newline="") as fichero:
        return [
            {"prompt": [{"role": "system", "content": SISTEMA},
                        {"role": "user", "content": fila["mensaje"]}],
             "completion": [{"role": "assistant", "content": fila["categoria"]}]}
            for fila in csv.DictReader(fichero)]


def cargar(adaptador=ADAPTADOR):
    base = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
    ruta = Path(adaptador)
    return PeftModel.from_pretrained(base, str(ruta if ruta.is_absolute() else AQUI / ruta))


def fallos(modelo, filas):
    """Los mensajes que el modelo contesta mal, con lo que dijo."""
    mal = []
    for fila in filas:
        entrada = tokenizador.apply_chat_template(
            fila["prompt"], add_generation_prompt=True, enable_thinking=False,
            return_dict=True, return_tensors="pt")
        with torch.inference_mode():
            salida = modelo.generate(**entrada, max_new_tokens=8, do_sample=False)
        nuevos = salida[0][entrada["input_ids"].shape[1]:]
        dicha = tokenizador.decode(nuevos, skip_special_tokens=True).strip()
        if dicha != fila["completion"][0]["content"]:
            mal.append((fila, dicha))
    return mal
