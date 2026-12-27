"""Código de la lección "Modelo abierto o servicio gestionado: comparar en un caso". Medir las cuatro opciones.

Mide aciertos y tiempo por mensaje de gpt-6-luna con instrucción, del modelo
sin ajustar, y de los dos adaptadores que guarda `propio.py`: uno entrenado con
la instrucción y otro solo con el mensaje. Al final compara tamaños.

    uv run python medir.py

Descarga Qwen/Qwen3.5-0.8B y llama a la API con los diez mensajes de prueba:
gasta saldo, unos céntimos. Copia .env.example como .env y pon tu clave. El
flujo de GitHub no lo ejecuta; comprueba que compila.
"""

import json
import statistics
import time
from pathlib import Path

import torch
from dotenv import load_dotenv
from openai import OpenAI
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import logging as tlog

MODELO = "Qwen/Qwen3.5-0.8B"
torch.set_num_threads(6)
tlog.disable_progress_bar()
tlog.set_verbosity_error()
load_dotenv()

AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"

prueba = [json.loads(linea) for linea in
          (CONJUNTO / "prueba.jsonl").read_text(encoding="utf-8").splitlines() if linea]
tokenizador = AutoTokenizer.from_pretrained(MODELO)
modelo = AutoModelForCausalLM.from_pretrained(MODELO, dtype=torch.float32)


def local(m, mensajes):
    entrada = tokenizador.apply_chat_template(
        mensajes, add_generation_prompt=True, enable_thinking=False,
        return_dict=True, return_tensors="pt",
    )
    with torch.inference_mode():
        salida = m.generate(**entrada, max_new_tokens=8, do_sample=False,
                            pad_token_id=tokenizador.eos_token_id)
    nuevos = salida[0, entrada["input_ids"].shape[1]:]
    return tokenizador.decode(nuevos, skip_special_tokens=True).strip()


def luna(mensajes):
    respuesta = OpenAI().responses.create(
        model="gpt-6-luna", instructions=mensajes[0]["content"],
        input=mensajes[1]["content"], reasoning={"effort": "none"}, max_output_tokens=16,
    )
    return respuesta.output_text.strip()


def medir(nombre, contestar, desde=0):
    """Aciertos y mediana de segundos de una forma de contestar."""
    aciertos, tiempos = 0, []
    for fila in prueba:
        inicio = time.perf_counter()
        respuesta = contestar(fila["prompt"][desde:])
        tiempos.append(time.perf_counter() - inicio)
        aciertos += respuesta == fila["completion"][0]["content"]
    mediana = statistics.median(tiempos)
    print(f"{nombre:32} {aciertos:2}/10 aciertos, {mediana:.1f} s por mensaje")


if __name__ == "__main__":
    medir("gpt-6-luna, con instrucción", luna)
    medir("Sin ajustar, con instrucción", lambda m: local(modelo, m))
    ajustado = PeftModel.from_pretrained(modelo, str(AQUI / "adaptador"), adapter_name="con")
    medir("Entrenado con ella, con ella", lambda m: local(ajustado, m))
    medir("Entrenado con ella, sin ella", lambda m: local(ajustado, m), desde=1)
    ajustado.load_adapter(str(AQUI / "adaptador_sin"), adapter_name="sin")  # la misma base
    ajustado.set_adapter("sin")
    medir("Entrenado sin ella, sin ella", lambda m: local(ajustado, m), desde=1)

    base = sum(p.numel() * p.element_size() for n, p in ajustado.named_parameters()
               if "lora_" not in n) / 1e6
    propio = (AQUI / "adaptador" / "adapter_model.safetensors").stat().st_size / 1e6
    print(f"Modelo base en memoria: {base:.0f} MB. Cada adaptador en disco: {propio:.1f} MB")
