"""Código de la lección "Servir el modelo: en local y en un servicio". Dieciséis mensajes de una en una y en lote.

Mide lo mismo de dos maneras: Contestar dieciséis mensajes uno tras otro, o
meterlos en un solo lote con relleno. Comprueba que las respuestas coinciden y
muestra el lado del relleno que cambia el resultado.

    uv run python lotes.py

Descarga Qwen/Qwen3.5-0.8B y trabaja en la CPU: no gasta API, pero tarda. El
flujo de GitHub no lo ejecuta; comprueba que compila. Necesita el adaptador de
`03-lora/04-primer-ajuste/salida/ajuste-v1`.
"""

import time
from pathlib import Path

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM

from fusionar import NOMBRE, leer, responder, tokenizador

AQUI = Path(__file__).resolve().parent
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
ADAPTADOR = AQUI.parents[1] / "03-lora" / "04-primer-ajuste" / "salida" / "ajuste-v1"

filas = leer(CONJUNTO / "validacion.jsonl")[:16]
base = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
modelo = PeftModel.from_pretrained(base, str(ADAPTADOR))
responder(modelo, filas[:1])  # la primera petición tarda más y no se cuenta

inicio = time.perf_counter()
una_a_una = responder(modelo, filas)
print(f"De una en una: {time.perf_counter() - inicio:.1f} s")


def en_lote(lado):
    tokenizador.padding_side = lado
    entrada = tokenizador.apply_chat_template(
        [fila["prompt"] for fila in filas], add_generation_prompt=True,
        enable_thinking=False, padding=True, return_dict=True, return_tensors="pt")
    inicio = time.perf_counter()
    with torch.inference_mode():
        salida = modelo.generate(**entrada, max_new_tokens=8, do_sample=False)
    segundos = time.perf_counter() - inicio
    respuestas = [r.strip() for r in tokenizador.batch_decode(
        salida[:, entrada["input_ids"].shape[1]:], skip_special_tokens=True)]
    iguales = sum(a == b for a, b in zip(una_a_una, respuestas))
    print(f"\nEn un lote con relleno {lado}: {segundos:.1f} s")
    print(f"Iguales que de una en una: {iguales} de {len(filas)}")
    print(f"Primeras seis: {respuestas[:6]}")


en_lote("right")
en_lote("left")
