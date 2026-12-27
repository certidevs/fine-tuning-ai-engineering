"""Código de la lección "Reentrenar: cuándo y con qué datos". Reentrenar con lo que falta.

Entrena una segunda versión del adaptador con el conjunto de siempre más los
treinta mensajes de las bicicletas, y guarda su ficha con las huellas de los
ficheros que usó.

    uv run python reentrenar.py

Descarga Qwen/Qwen3.5-0.8B y entrena en la CPU: no gasta API, pero tarda. El
flujo de GitHub no lo ejecuta; comprueba que compila. Deja el adaptador en
`salida/ajuste-v2`, que es lo que lee `comparar.py`.
"""

import hashlib
import json
import warnings
from pathlib import Path

import datasets
import torch
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import SFTConfig, SFTTrainer

from modelo import CONJUNTO, AQUI, NOMBRE, leer_csv, leer_jsonl

datasets.disable_progress_bar()
warnings.filterwarnings("ignore", message="Could not find a config file")

DESTINO = AQUI / "salida" / "ajuste-v2"
filas = leer_jsonl(CONJUNTO / "entrenamiento.jsonl") + leer_csv(AQUI / "bicis.csv")
datos = datasets.Dataset.from_list(
    [{"prompt": f["prompt"], "completion": f["completion"]} for f in filas])
print(f"Entrenando con {len(datos)} mensajes")

config = SFTConfig(
    output_dir=str(DESTINO), num_train_epochs=1, per_device_train_batch_size=8,
    learning_rate=1e-4, logging_steps=10, save_strategy="no", use_cpu=True,
    bf16=False, seed=42, report_to="none", disable_tqdm=True,
)
entrenador = SFTTrainer(
    model=AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32),
    args=config,
    train_dataset=datos,
    peft_config=LoraConfig(
        r=8, lora_alpha=16, target_modules="all-linear", task_type="CAUSAL_LM"),
    processing_class=AutoTokenizer.from_pretrained(NOMBRE),
)
entrenador.train()
entrenador.save_model(str(DESTINO))

huellas = {
    nombre: hashlib.sha256(ruta.read_bytes()).hexdigest() for nombre, ruta in (
        ("entrenamiento.jsonl", CONJUNTO / "entrenamiento.jsonl"),
        ("bicis.csv", AQUI / "bicis.csv"),
        ("validacion.jsonl", CONJUNTO / "validacion.jsonl"),
        ("prueba.jsonl", CONJUNTO / "prueba.jsonl"))}
ficha = {
    "modelo_base": NOMBRE, "datos": huellas, "mensajes": len(datos),
    "lora": {"r": 8, "lora_alpha": 16, "target_modules": "all-linear"},
    "entrenamiento": {"epocas": 1, "lote": 8, "tasa": 1e-4, "semilla": 42},
}
DESTINO.mkdir(parents=True, exist_ok=True)
(DESTINO / "ficha.json").write_text(json.dumps(ficha, indent=2) + "\n", encoding="utf-8")
print(f"Adaptador guardado en {DESTINO}")
