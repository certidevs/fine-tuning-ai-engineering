"""Código de la lección "Servir el modelo: en local y en un servicio". Fusionar el adaptador en el modelo.

Contesta los cincuenta y cinco mensajes con el adaptador suelto, fusiona el
adaptador en los pesos, guarda el resultado en `salida/fusionado`, lo vuelve a
leer de disco y comprueba que contesta lo mismo.

    uv run python fusionar.py

Descarga Qwen/Qwen3.5-0.8B y trabaja en la CPU: no gasta API, pero tarda. El
flujo de GitHub no lo ejecuta; comprueba que compila. Necesita el adaptador de
`03-lora/04-primer-ajuste/salida/ajuste-v1`.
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
# El conjunto lo preparó la lección 04 del módulo 02 y el adaptador lo guarda
# la lección 04 del módulo 03.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
ADAPTADOR = AQUI.parents[1] / "03-lora" / "04-primer-ajuste" / "salida" / "ajuste-v1"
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


if __name__ == "__main__":
    filas = leer(CONJUNTO / "prueba.jsonl") + leer(CONJUNTO / "validacion.jsonl")
    base = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
    modelo = PeftModel.from_pretrained(base, str(ADAPTADOR))
    suelto = responder(modelo, filas)

    destino = AQUI / "salida" / "fusionado"
    fusionado = modelo.merge_and_unload()
    fusionado.to(torch.bfloat16).save_pretrained(str(destino))
    tokenizador.save_pretrained(str(destino))
    releido = AutoModelForCausalLM.from_pretrained(str(destino), dtype=torch.float32)
    iguales = sum(a == b for a, b in zip(suelto, responder(releido, filas)))

    print(f"Iguales con el adaptador suelto y fusionado: {iguales} de {len(filas)}")
