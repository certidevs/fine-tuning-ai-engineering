"""Código de la lección "Destilar un modelo grande en uno pequeño": medir los dos adaptadores.

Carga el modelo base y le pega los dos adaptadores, el de las respuestas de la
persona y el de las del profesor, y mide los aciertos en prueba y en validación
de los tres casos: sin adaptador, con el de la persona y con el del profesor.

    uv run python medir.py

Descarga Qwen/Qwen3.5-0.8B y trabaja en la CPU: no gasta API, pero tarda. El
flujo de GitHub no lo ejecuta; comprueba que compila. Necesita los adaptadores
que guardan `entrenar.py` en `salida/personas` y `salida/destilado`.
"""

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

NOMBRE = "Qwen/Qwen3.5-0.8B"
AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
tokenizador = AutoTokenizer.from_pretrained(NOMBRE)


def leer(ruta):
    with open(ruta, encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero if linea.strip()]


def responder(modelo, filas):
    respuestas = []
    for fila in filas:
        entrada = tokenizador.apply_chat_template(
            fila["prompt"], add_generation_prompt=True, enable_thinking=False,
            return_dict=True, return_tensors="pt")
        with torch.inference_mode():
            salida = modelo.generate(**entrada, max_new_tokens=8, do_sample=False)
        nuevos = salida[0][entrada["input_ids"].shape[1]:]
        respuestas.append(
            tokenizador.decode(nuevos, skip_special_tokens=True).strip())
    return respuestas


def cargar():
    base = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
    modelo = PeftModel.from_pretrained(
        base, str(AQUI / "salida" / "personas"), adapter_name="personas")
    modelo.load_adapter(str(AQUI / "salida" / "destilado"), adapter_name="destilado")
    return modelo


if __name__ == "__main__":
    prueba, validacion = leer(CONJUNTO / "prueba.jsonl"), leer(CONJUNTO / "validacion.jsonl")
    filas = prueba + validacion
    modelo = cargar()
    with modelo.disable_adapter():
        dichas = {"sin ajustar": responder(modelo, filas)}
    for nombre in ("personas", "destilado"):
        modelo.set_adapter(nombre)
        dichas[nombre] = responder(modelo, filas)

    print(f"{'modelo':<14}{'prueba':>8}{'validación':>13}")
    for nombre, respuestas in dichas.items():
        bien = [r == f["completion"][0]["content"]
                for r, f in zip(respuestas, filas)]
        en_prueba = sum(bien[:len(prueba)])
        en_validacion = sum(bien[len(prueba):])
        print(f"{nombre:<14}{en_prueba:5d}/{len(prueba)}"
              f"{en_validacion:9d}/{len(validacion)}")
