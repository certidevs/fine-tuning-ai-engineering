"""Código de la lección "Destilar un modelo grande en uno pequeño": entrenar el adaptador del modelo pequeño.

Entrena un adaptador LoRA con el fichero JSONL que le pases y lo guarda en la
carpeta de destino. Sirve para las dos mitades de la destilación: lo que
contestó el profesor y lo que contestó la persona.

    uv run python entrenar.py destilado.jsonl salida/destilado
    uv run python entrenar.py personas.jsonl salida/personas

Descarga Qwen/Qwen3.5-0.8B y entrena en la CPU: no gasta API, pero tarda. El
flujo de GitHub no lo ejecuta; comprueba que compila.
"""

import sys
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
if len(sys.argv) != 3:
    sys.exit("Uso: python entrenar.py <datos.jsonl> <destino>")
fichero, destino = sys.argv[1], Path(sys.argv[2])

datos = datasets.load_dataset("json", data_files=fichero, split="train")
config = SFTConfig(
    output_dir=str(destino), num_train_epochs=1, per_device_train_batch_size=8,
    learning_rate=1e-4, logging_steps=5, save_strategy="no", use_cpu=True,
    bf16=False, seed=42, report_to="none", disable_tqdm=True,
)
entrenador = SFTTrainer(
    model=AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32),
    args=config,
    train_dataset=datos.select_columns(["prompt", "completion"]),
    peft_config=LoraConfig(
        r=8, lora_alpha=16, target_modules="all-linear", task_type="CAUSAL_LM"),
    processing_class=AutoTokenizer.from_pretrained(NOMBRE),
)
entrenador.train()
entrenador.save_model(str(destino))
print(f"Adaptador guardado en {destino}")
