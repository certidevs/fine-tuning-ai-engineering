"""Código de la lección "Tu primer ajuste con LoRA".

Entrena un adaptador LoRA sobre el conjunto de Brújula con TRL y guarda el
adaptador en `salida/ajuste-v1`, con una ficha que apunta los hiperparámetros y
las huellas SHA-256 de los ficheros de datos.

    uv run python ajustar.py

Descarga Qwen/Qwen3.5-0.8B y entrena en la CPU: no gasta API, pero tarda. Por
eso el flujo de GitHub solo comprueba que este fichero compila.
"""

import hashlib
import json
import time
import warnings
from pathlib import Path

import datasets
import torch
from huggingface_hub.utils import logging as avisos_hub
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer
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
DESTINO = AQUI / "salida" / "ajuste-v1"
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
FICHEROS = {"train": "entrenamiento.jsonl", "validation": "validacion.jsonl"}

datos = datasets.load_dataset("json", data_files={
    parte: str(CONJUNTO / nombre) for parte, nombre in FICHEROS.items()})
datos = datos.select_columns(["prompt", "completion"])
lora = LoraConfig(r=8, lora_alpha=16, target_modules="all-linear", task_type="CAUSAL_LM")
config = SFTConfig(
    output_dir=str(DESTINO),
    num_train_epochs=1,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    learning_rate=1e-4,
    logging_steps=4,
    eval_strategy="steps",
    eval_steps=11,
    save_strategy="no",
    use_cpu=True,
    bf16=False,
    seed=42,
    report_to="none",
    disable_tqdm=True,
)
modelo = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
entrenador = SFTTrainer(
    model=modelo,
    args=config,
    train_dataset=datos["train"],
    eval_dataset=datos["validation"],
    peft_config=lora,
    processing_class=AutoTokenizer.from_pretrained(NOMBRE),
)
inicio = time.time()
entrenador.train()
minutos = (time.time() - inicio) / 60
entrenador.save_model(str(DESTINO))

huellas = {
    nombre: hashlib.sha256((CONJUNTO / nombre).read_bytes()).hexdigest()
    for nombre in (*FICHEROS.values(), "prueba.jsonl")
}
ficha = {
    "modelo_base": NOMBRE,
    "datos": huellas,
    "lora": {"r": 8, "lora_alpha": 16, "target_modules": "all-linear"},
    "entrenamiento": {"epocas": 1, "lote": 8, "tasa": 1e-4, "semilla": 42},
}
DESTINO.mkdir(parents=True, exist_ok=True)
(DESTINO / "ficha.json").write_text(json.dumps(ficha, indent=2) + "\n", encoding="utf-8")
print(f"Adaptador guardado en {DESTINO} tras {minutos:.0f} minutos")