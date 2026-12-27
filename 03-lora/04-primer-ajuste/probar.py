"""Código de la lección "Tu primer ajuste con LoRA": probar el adaptador.

Compara, en los diez mensajes de prueba, lo que contesta el modelo de partida y
lo que contesta con el adaptador de `salida/ajuste-v1`, y lista los fallos que
quedan en validación.

    uv run python probar.py

Necesita el adaptador que guarda `ajustar.py`. Descarga Qwen/Qwen3.5-0.8B y
trabaja en la CPU: no gasta API, pero tarda. El flujo de GitHub solo comprueba
que este fichero compila.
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
tokenizador = AutoTokenizer.from_pretrained(NOMBRE)


def leer(ruta):
    with open(ruta, encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero]


def responder(modelo, filas):
    respuestas = []
    for fila in filas:
        entrada = tokenizador.apply_chat_template(
            fila["prompt"], add_generation_prompt=True, enable_thinking=False,
            return_dict=True, return_tensors="pt")
        with torch.inference_mode():
            salida = modelo.generate(**entrada, max_new_tokens=8, do_sample=False)
        nuevos = salida[0][entrada["input_ids"].shape[1]:]
        respuestas.append(tokenizador.decode(nuevos, skip_special_tokens=True).strip())
    return respuestas


def correcta(fila):
    return fila["completion"][0]["content"]


if __name__ == "__main__":
    # El conjunto lo preparó la lección 04 del módulo 02.
    conjunto = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
    prueba, validacion = leer(conjunto / "prueba.jsonl"), leer(conjunto / "validacion.jsonl")
    modelo = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
    antes = responder(modelo, prueba)
    modelo = PeftModel.from_pretrained(modelo, str(AQUI / "salida" / "ajuste-v1"))
    despues = responder(modelo, prueba)

    print(f"{'id':<4}{'correcta':<12}{'sin ajustar':<14}ajustado")
    for fila, a, d in zip(prueba, antes, despues):
        marca = "" if d == correcta(fila) else "  FALLA"
        print(f"{fila['id']:<4}{correcta(fila):<12}{a[:12]:<14}{d}{marca}")
    for nombre, respuestas in (("Sin ajustar", antes), ("Ajustado", despues)):
        bien = sum(r == correcta(f) for r, f in zip(respuestas, prueba))
        print(f"{nombre}: {bien}/{len(prueba)} en la prueba")

    dichas = responder(modelo, validacion)
    fallos = [(f, d) for f, d in zip(validacion, dichas) if d != correcta(f)]
    print(f"Ajustado en validación: {len(validacion) - len(fallos)}/{len(validacion)}")
    for fila, dicha in fallos:
        print(f"  era {correcta(fila)} y dijo {dicha}: {fila['prompt'][1]['content']}")
