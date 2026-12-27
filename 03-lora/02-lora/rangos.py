"""Código de la lección "LoRA y otras técnicas eficientes en parámetros": qué acierta cada rango.

Entrena un adaptador LoRA sobre quince ejemplos de Brújula con los rangos 4, 8
y 32, y sin entrenar nada, y mide los aciertos en validación. Guarda cada
resultado en `registros/rango-NN.json` para no repetir la corrida.

    uv run python rangos.py

Descarga Qwen/Qwen3.5-0.8B y entrena en la CPU: no gasta API, pero cada rango
tarda. Por eso el flujo de GitHub solo comprueba que este fichero compila.
"""

import json
import random
import warnings
from pathlib import Path

import datasets
import torch
from huggingface_hub.utils import logging as avisos_hub
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, PrinterCallback
from transformers.utils import logging
from trl import SFTConfig, SFTTrainer

avisos_hub.set_verbosity_error()
logging.set_verbosity_error()
logging.disable_progress_bar()
datasets.disable_progress_bar()
warnings.filterwarnings("ignore", message="Could not find a config file")
torch.set_num_threads(6)

NOMBRE = "Qwen/Qwen3.5-0.8B"
AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
BASE = {"ejemplos": 15, "epocas": 3, "tasa": 1e-4, "semilla": 42}
tokenizador = AutoTokenizer.from_pretrained(NOMBRE)


def leer(ruta):
    with open(ruta, encoding="utf-8") as fichero:
        filas = [json.loads(linea) for linea in fichero]
    return [{"prompt": f["prompt"], "completion": f["completion"]} for f in filas]


def quince_ejemplos():
    """Tres de cada categoría, al azar y siempre los mismos."""
    azar = random.Random(42)
    grupos = {}
    for fila in leer(CONJUNTO / "entrenamiento.jsonl"):
        grupos.setdefault(fila["completion"][0]["content"], []).append(fila)
    return [fila for grupo in grupos.values() for fila in azar.sample(grupo, 3)]


def aciertos(modelo):
    validacion, total = leer(CONJUNTO / "validacion.jsonl"), 0
    tokenizador.padding_side = "left"      # al generar, el relleno va delante
    for i in range(0, len(validacion), 8):
        lote = validacion[i:i + 8]
        entrada = tokenizador.apply_chat_template(
            [f["prompt"] for f in lote], add_generation_prompt=True, enable_thinking=False,
            padding=True, return_dict=True, return_tensors="pt")
        with torch.inference_mode():
            salida = modelo.generate(**entrada, max_new_tokens=8, do_sample=False)
        nuevos = salida[:, entrada["input_ids"].shape[1]:]
        textos = tokenizador.batch_decode(nuevos, skip_special_tokens=True)
        for texto, fila in zip(textos, lote):
            total += texto.strip() == fila["completion"][0]["content"]
    tokenizador.padding_side = "right"     # y para entrenar, detrás
    return total


def medir(rango):
    modelo = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
    if rango == 0:
        return aciertos(modelo.eval())
    lora = LoraConfig(r=rango, lora_alpha=2 * rango, target_modules="all-linear",
                      task_type="CAUSAL_LM")
    config = SFTConfig(
        output_dir=str(AQUI / "salida" / "rangos"), num_train_epochs=3, per_device_train_batch_size=8,
        learning_rate=BASE["tasa"], save_strategy="no", seed=BASE["semilla"], use_cpu=True,
        bf16=False, report_to="none", disable_tqdm=True)
    entrenador = SFTTrainer(
        model=modelo, args=config, peft_config=lora, processing_class=tokenizador,
        train_dataset=datasets.Dataset.from_list(quince_ejemplos()))
    entrenador.remove_callback(PrinterCallback)
    entrenador.train()
    return aciertos(entrenador.model.eval())


def main():
    registros = AQUI / "registros"
    registros.mkdir(exist_ok=True)
    for rango in (0, 4, 8, 32):
        ruta = registros / f"rango-{rango}.json"
        if not ruta.exists():
            ruta.write_text(json.dumps({"aciertos": medir(rango)}), encoding="utf-8")
        total = json.loads(ruta.read_text(encoding="utf-8"))["aciertos"]
        nombre = f"rango {rango}" if rango else "sin entrenar"
        print(f"{nombre:<13} validación {total}/{len(leer(CONJUNTO / 'validacion.jsonl'))}")


if __name__ == "__main__":
    main()
