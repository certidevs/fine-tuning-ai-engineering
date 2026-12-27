"""Código de la lección "Qué es el ajuste fino y qué cambia en el modelo".

Entrena un adaptador LoRA sobre los treinta primeros mensajes de Brújula con
Qwen3.5-0.8B en CPU, y guarda la evidencia en salida/resultado.json.

Descarga el modelo (varios GB) y entrena en tu ordenador: es gratis, pero
tarda. El flujo de GitHub no lo ejecuta; solo comprueba que compila.
"""

import csv
import json
import logging
from pathlib import Path

import torch
from datasets import Dataset
from huggingface_hub import snapshot_download
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import logging as tlog
from trl import SFTConfig, SFTTrainer

AQUI = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"
SALIDA = AQUI / "salida"

modelo_id = "Qwen/Qwen3.5-0.8B"
torch.set_num_threads(4)
tlog.disable_progress_bar()
tlog.set_verbosity_error()
logging.getLogger("transformers").setLevel(logging.ERROR)

with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
    filas = list(csv.DictReader(fichero))
entrenamiento, prueba = filas[:30], filas[30:]
datos = Dataset.from_list([
    {"prompt": [{"role": "user", "content": fila["texto"]}],
     "completion": [{"role": "assistant", "content": fila["categoria"]}]}
    for fila in entrenamiento
])

tokenizador = AutoTokenizer.from_pretrained(modelo_id)
modelo = AutoModelForCausalLM.from_pretrained(modelo_id, dtype=torch.float32)
config = SFTConfig(
    output_dir=str(SALIDA / "entrenamiento"), num_train_epochs=3,
    per_device_train_batch_size=2, learning_rate=2e-4, max_length=256,
    use_cpu=True, bf16=False, fp16=False, activation_checkpointing=False,
    completion_only_loss=True, logging_strategy="no",
    save_strategy="no", report_to="none", disable_tqdm=True, seed=42,
)
entrenador = SFTTrainer(
    model=modelo, args=config, train_dataset=datos,
    peft_config=LoraConfig(
        r=8, lora_alpha=16, lora_dropout=0.05, target_modules="all-linear",
    ),
    processing_class=tokenizador,
)
resultado = entrenador.train()
adaptador = SALIDA / "adaptador"
entrenador.save_model(str(adaptador))

parametros_base = sum(
    p.numel() for p in entrenador.model.parameters() if not p.requires_grad
)
parametros_lora = sum(
    p.numel() for p in entrenador.model.parameters() if p.requires_grad
)
ruta_base = Path(snapshot_download(modelo_id, local_files_only=True))
tamano_base = sum(p.stat().st_size for p in ruta_base.glob("*.safetensors"))
tamano_adaptador = (adaptador / "adapter_model.safetensors").stat().st_size
entrenador.model.eval()


def generar(conversaciones, max_tokens):
    tokenizador.padding_side = "left"
    if tokenizador.pad_token_id is None:
        tokenizador.pad_token = tokenizador.eos_token
    lote = tokenizador.apply_chat_template(
        conversaciones, tokenize=True, add_generation_prompt=True,
        enable_thinking=False, return_dict=True, return_tensors="pt", padding=True,
    )
    with torch.inference_mode():
        salida = entrenador.model.generate(
            **lote, max_new_tokens=max_tokens, do_sample=False,
            pad_token_id=tokenizador.pad_token_id,
            eos_token_id=tokenizador.eos_token_id,
        )
    ancho = lote["input_ids"].shape[1]
    return [tokenizador.decode(fila[ancho:], skip_special_tokens=True).strip()
            for fila in salida]


conversaciones = [[{"role": "user", "content": fila["texto"]}] for fila in prueba]
with entrenador.model.disable_adapter():
    respuestas_base = generar(conversaciones, 48)
respuestas_lora = generar(conversaciones, 16)

pregunta_precio = [
    {"role": "system",
     "content": "Eres atención al cliente de Brújula. Da un precio concreto."},
    {"role": "user",
     "content": "Acabamos de incorporar la tienda Cabrales 3P. ¿Cuánto cuesta?"},
]
with entrenador.model.disable_adapter():
    precio_base = generar([pregunta_precio], 64)[0]
precio_lora = generar([pregunta_precio], 64)[0]

aciertos_base = sum(
    r.strip().lower() == f["categoria"]
    for r, f in zip(respuestas_base, prueba, strict=True)
)
aciertos_lora = sum(
    r.strip().lower() == f["categoria"]
    for r, f in zip(respuestas_lora, prueba, strict=True)
)
evidencia = {
    "filas_entrenamiento": len(entrenamiento), "filas_prueba": len(prueba),
    "perdida_final": round(float(resultado.training_loss), 4),
    "parametros_base": parametros_base, "parametros_lora": parametros_lora,
    "tamano_base": tamano_base, "tamano_adaptador": tamano_adaptador,
    "misma_consulta": {
        "texto": prueba[0]["texto"], "categoria": prueba[0]["categoria"],
        "base": respuestas_base[0], "lora": respuestas_lora[0],
    },
    "aciertos_base": aciertos_base, "aciertos_lora": aciertos_lora,
    "predicciones": [
        {"id": f["mensaje_id"], "esperada": f["categoria"], "lora": l}
        for f, l in zip(prueba, respuestas_lora, strict=True)
    ],
    "precio": {"pregunta": pregunta_precio[1]["content"],
               "base": precio_base, "lora": precio_lora},
}
SALIDA.mkdir(parents=True, exist_ok=True)
(SALIDA / "resultado.json").write_text(
    json.dumps(evidencia, ensure_ascii=False, indent=2), encoding="utf-8"
)