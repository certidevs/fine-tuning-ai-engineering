"""Código de la lección "Cuantización: menos memoria, misma tarea". Memoria y tiempo por precisión.

Carga el modelo con el adaptador en 32, 16, 8 y 4 bits, y mide por cada uno
cuántos megabytes ocupa, cuántos segundos tarda por mensaje y cuántos aciertos
saca en los diez mensajes de prueba. Pásale las precisiones que quieras medir.

    uv run python medir.py 32 16
    uv run python medir.py 4

Cada precisión descarga el modelo y lo carga en la CPU: no gasta API, pero
tarda. El flujo de GitHub no lo ejecuta; comprueba que compila.
"""

import io
import json
import logging as registro
import statistics
import sys
from pathlib import Path
import time
import warnings

warnings.filterwarnings("ignore", category=SyntaxWarning)
registro.disable(registro.WARNING)

import torch
from huggingface_hub.utils import logging as avisos_hub
from peft import PeftModel
from torchao.quantization import Int8WeightOnlyConfig
from transformers import (
    AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, TorchAoConfig)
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
FICHERO = CONJUNTO / "prueba.jsonl"
NF4 = BitsAndBytesConfig(
    load_in_4bit=True, bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float32)
OPCIONES = {
    "32": {"dtype": torch.float32},
    "16": {"dtype": torch.bfloat16},
    "8": {"dtype": torch.float32,
          "quantization_config": TorchAoConfig(Int8WeightOnlyConfig())},
    "4": {"dtype": torch.float32, "quantization_config": NF4},
}


def megas(modelo):
    copia = io.BytesIO()
    torch.save(modelo.state_dict(), copia)
    return copia.tell() / 1e6


def responder(tokenizador, modelo, fila):
    entrada = tokenizador.apply_chat_template(
        fila["prompt"], add_generation_prompt=True, enable_thinking=False,
        return_dict=True, return_tensors="pt")
    with torch.inference_mode():
        salida = modelo.generate(**entrada, max_new_tokens=8, do_sample=False)
    nuevos = salida[0][entrada["input_ids"].shape[1]:]
    return tokenizador.decode(nuevos, skip_special_tokens=True).strip()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Uso: python medir.py 32 16 8 4  (las precisiones a medir)")
    tokenizador = AutoTokenizer.from_pretrained(NOMBRE)
    filas = [json.loads(linea) for linea in
             FICHERO.read_text(encoding="utf-8").splitlines() if linea]
    print(f"{'bits':<6}{'MB':>6}{'s/mensaje':>11}{'aciertos':>10}")
    for bits in sys.argv[1:]:
        base = AutoModelForCausalLM.from_pretrained(
            NOMBRE, device_map="cpu", **OPCIONES[bits])
        modelo = PeftModel.from_pretrained(base, str(ADAPTADOR))
        tiempos, bien = [], 0
        for fila in filas:
            inicio = time.perf_counter()
            dicha = responder(tokenizador, modelo, fila)
            tiempos.append(time.perf_counter() - inicio)
            bien += dicha == fila["completion"][0]["content"]
        print(f"{bits:<6}{megas(modelo):6.0f}{statistics.median(tiempos):11.2f}"
              f"{bien:7d}/{len(filas)}", flush=True)
        del base, modelo
