"""Código de la lección "Hiperparámetros que importan y cómo leer las curvas": seis pruebas, un registro por prueba.

Entrena un adaptador por cada combinación de ejemplos, épocas, tasa y semilla,
y guarda en `registros/NN.json` los aciertos y la curva de pérdidas. Si el
registro ya existe, no entrena otra vez: solo lo lee. Después `curvas.ipynb`
dibuja esas curvas.

    uv run python probar_valores.py

Descarga Qwen/Qwen3.5-0.8B y entrena seis veces en la CPU: no gasta API, pero
tarda horas. El flujo de GitHub solo comprueba que este fichero compila.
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
PRUEBAS = {
    "base": {},
    "tasa alta": {"tasa": 1e-3},
    "tasa baja": {"tasa": 1e-5},
    "más épocas": {"epocas": 8},
    "doble de ejemplos": {"ejemplos": 30},
    "otra semilla": {"semilla": 7},
}
tokenizador = AutoTokenizer.from_pretrained(NOMBRE)


def leer(ruta):
    with open(ruta, encoding="utf-8") as fichero:
        filas = [json.loads(linea) for linea in fichero]
    return [{"prompt": f["prompt"], "completion": f["completion"]} for f in filas]


def repartidos(filas, cuantos, semilla):
    """`cuantos` ejemplos al azar, los mismos de cada categoría."""
    azar = random.Random(semilla)
    grupos = {}
    for fila in filas:
        grupos.setdefault(fila["completion"][0]["content"], []).append(fila)
    por_categoria = cuantos // len(grupos)
    return [fila for grupo in grupos.values() for fila in azar.sample(grupo, por_categoria)]


def aciertos(modelo, filas):
    total = 0
    tokenizador.padding_side = "left"      # al generar, el relleno va delante
    for i in range(0, len(filas), 8):
        lote = filas[i:i + 8]
        entrada = tokenizador.apply_chat_template(
            [f["prompt"] for f in lote], add_generation_prompt=True, enable_thinking=False,
            padding=True, return_dict=True, return_tensors="pt")
        with torch.inference_mode():
            salida = modelo.generate(**entrada, max_new_tokens=8, do_sample=False)
        nuevos = salida[:, entrada["input_ids"].shape[1]:]
        textos = tokenizador.batch_decode(nuevos, skip_special_tokens=True)
        for texto, fila in zip(textos, lote):
            total += texto.strip() == fila["completion"][0]["content"]
    tokenizador.padding_side = "right"
    return total


def entrenar(ajustes):
    valores = BASE | ajustes
    validacion = leer(CONJUNTO / "validacion.jsonl")
    config = SFTConfig(
        output_dir=str(AQUI / "salida" / "valores"), num_train_epochs=valores["epocas"],
        per_device_train_batch_size=8, per_device_eval_batch_size=8,
        learning_rate=valores["tasa"], logging_steps=1, eval_strategy="steps", eval_steps=1,
        save_strategy="no", seed=valores["semilla"], use_cpu=True, bf16=False,
        report_to="none", disable_tqdm=True)
    ejemplos = repartidos(
        leer(CONJUNTO / "entrenamiento.jsonl"), valores["ejemplos"], valores["semilla"])
    entrenador = SFTTrainer(
        model=AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32),
        args=config,
        train_dataset=datasets.Dataset.from_list(ejemplos),
        eval_dataset=datasets.Dataset.from_list(repartidos(validacion, 15, 0)),
        peft_config=LoraConfig(r=8, lora_alpha=16, target_modules="all-linear",
                               task_type="CAUSAL_LM"),
        processing_class=tokenizador)
    entrenador.remove_callback(PrinterCallback)
    entrenador.train()
    return {**valores, "aciertos": aciertos(entrenador.model.eval(), validacion),
            "registro": entrenador.state.log_history}


def main():
    registros = AQUI / "registros"
    registros.mkdir(exist_ok=True)
    for numero, (nombre, ajustes) in enumerate(PRUEBAS.items(), 1):
        ruta = registros / f"{numero}.json"
        if not ruta.exists():
            resultado = {"nombre": nombre, **entrenar(ajustes)}
            ruta.write_text(json.dumps(resultado, ensure_ascii=False), encoding="utf-8")
        r = json.loads(ruta.read_text(encoding="utf-8"))
        print(f"{r['nombre']:<18} {r['ejemplos']:>3} ejemplos  {r['epocas']} épocas  "
              f"tasa {r['tasa']:.0e}  validación {r['aciertos']}/{len(leer(CONJUNTO / 'validacion.jsonl'))}")


if __name__ == "__main__":
    main()
