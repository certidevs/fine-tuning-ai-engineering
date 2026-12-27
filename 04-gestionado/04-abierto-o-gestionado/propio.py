"""Código de la lección "Modelo abierto o servicio gestionado: comparar en un caso". Tu propio adaptador.

Entrena un adaptador LoRA en la CPU con veinte ejemplos por categoría, con la
instrucción del sistema y sin ella. Guarda cada adaptador aquí al lado, en
`adaptador` y en `adaptador_sin`, para compararlos después con `medir.py`.

    uv run python propio.py
    uv run python propio.py --sin-instruccion

Descarga Qwen/Qwen3.5-0.8B y entrena en la CPU: no gasta API, pero tarda. El
flujo de GitHub no lo ejecuta; comprueba que compila.
"""

import json
import os
import sys
import time
from pathlib import Path

os.environ["HF_HUB_VERBOSITY"] = "error"  # sin avisos de descarga

import torch
from datasets import Dataset, disable_progress_bar
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, PrinterCallback
from transformers.utils import logging as tlog
from trl import SFTConfig, SFTTrainer

MODELO = "Qwen/Qwen3.5-0.8B"
CON_INSTRUCCION = "--sin-instruccion" not in sys.argv
AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
torch.set_num_threads(6)
disable_progress_bar()
tlog.disable_progress_bar()
tlog.set_verbosity_error()

filas = [json.loads(linea) for linea in
         (CONJUNTO / "entrenamiento.jsonl").read_text(encoding="utf-8").splitlines() if linea]
# 20 ejemplos de cada categoría: suficiente para una prueba en CPU
elegidas, cuenta = [], {}
for fila in filas:
    categoria = fila["completion"][0]["content"]
    if cuenta.get(categoria, 0) < 20:
        cuenta[categoria] = cuenta.get(categoria, 0) + 1
        prompt = fila["prompt"] if CON_INSTRUCCION else fila["prompt"][1:]
        elegidas.append({"prompt": prompt, "completion": fila["completion"]})

tokenizador = AutoTokenizer.from_pretrained(MODELO)
entrenador = SFTTrainer(
    model=AutoModelForCausalLM.from_pretrained(MODELO, dtype=torch.float32),
    processing_class=tokenizador,
    train_dataset=Dataset.from_list(elegidas),
    peft_config=LoraConfig(
        r=8, lora_alpha=16, target_modules="all-linear", task_type="CAUSAL_LM"
    ),
    args=SFTConfig(
        output_dir=str(AQUI / "salida"), num_train_epochs=1, per_device_train_batch_size=4,
        learning_rate=2e-4, use_cpu=True, bf16=False, completion_only_loss=True,
        logging_strategy="no", save_strategy="no", report_to="none", disable_tqdm=True,
    ),
)
entrenador.remove_callback(PrinterCallback)  # no imprime las métricas internas
inicio = time.perf_counter()
entrenador.train()
destino = AQUI / ("adaptador" if CON_INSTRUCCION else "adaptador_sin")
entrenador.save_model(str(destino))
minutos = (time.perf_counter() - inicio) / 60
print(f"{destino.name}: {len(elegidas)} ejemplos en {minutos:.1f} minutos")
