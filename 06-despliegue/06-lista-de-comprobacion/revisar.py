"""Código de la lección "Lista de comprobación antes de producción": los seis puntos antes de publicar.

Comprueba, uno por uno, lo que hay que comprobar antes de publicar un adaptador:
que las huellas de los datos son las de la ficha y que la prueba no se vio al
entrenar, que la ficha está completa, que la tarea pasa el mínimo, que no se
pierden aciertos de la versión anterior, cuánto cuesta la opción de reserva y si
el servicio tiene límite, vuelta atrás, revisión y responsable.

    uv run python revisar.py

Descarga Qwen/Qwen3.5-0.8B, necesita el adaptador que apunta `produccion.json` y
llama a la API con los diez mensajes de prueba para medir la opción de reserva:
no reentrena, pero gasta unos céntimos. Copia .env.example como .env y pon tu
clave. El flujo de GitHub no lo ejecuta; comprueba que compila.
"""

import hashlib
import json
from datetime import date
from pathlib import Path

import torch
from dotenv import load_dotenv
from huggingface_hub.utils import logging as avisos_hub
from openai import OpenAI
from peft import PeftModel
from pydantic import ValidationError
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import logging

from contrato import Peticion

avisos_hub.set_verbosity_error()
logging.set_verbosity_error()
logging.disable_progress_bar()
torch.set_num_threads(6)
load_dotenv()

AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
NOMBRE = "Qwen/Qwen3.5-0.8B"
INSTRUCCION = """Clasifica mensajes de clientes de Brújula,
una tienda de material de montaña.
Responde solo con una categoría, en minúsculas y sin tildes:
devolucion: cambiar de talla o devolver un artículo, o un artículo equivocado.
envio: plazos, seguimiento, dirección, anulación del envío o paquete incompleto.
garantia: un producto roto, que falla o que no funciona.
producto: dudas sobre un artículo antes de comprarlo y precios para grupos.
cobro: cargos, facturas, importes cobrados y dinero de pedidos anulados."""
tokenizador = AutoTokenizer.from_pretrained(NOMBRE)
resultados = []


def leer(ruta):
    with open(ruta, encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero if linea.strip()]


def aciertos(modelo, filas):
    bien = []
    for fila in filas:
        entrada = tokenizador.apply_chat_template(
            fila["prompt"], add_generation_prompt=True, enable_thinking=False,
            return_dict=True, return_tensors="pt")
        with torch.inference_mode():
            salida = modelo.generate(**entrada, max_new_tokens=8, do_sample=False)
        nuevos = salida[0][entrada["input_ids"].shape[1]:]
        dicha = tokenizador.decode(nuevos, skip_special_tokens=True).strip()
        bien.append(dicha == fila["completion"][0]["content"])
    return bien


def anotar(nombre, bien, detalle):
    resultados.append(bien)
    print(f"{'OK' if bien else 'FALLA':<6}{nombre:<14}{detalle}")


def ruta_de(valor):
    ruta = Path(valor)
    return ruta if ruta.is_absolute() else AQUI / ruta


config = json.loads((AQUI / "produccion.json").read_text(encoding="utf-8"))
adaptador = ruta_de(config["adaptador"])
ficha = json.loads((adaptador / "ficha.json").read_text(encoding="utf-8"))
prueba = leer(CONJUNTO / "prueba.jsonl")
usados = leer(CONJUNTO / "entrenamiento.jsonl") + leer(CONJUNTO / "validacion.jsonl")
minimo = config["minimo_aciertos"] * len(prueba)

iguales = all(
    hashlib.sha256((CONJUNTO / nombre).read_bytes()).hexdigest() == h
    for nombre, h in ficha["datos"].items())
vistos = {f["origen_id"] for f in usados}
fugas = sum(f["origen_id"] in vistos for f in prueba)
anotar("datos", iguales and not fugas,
       f"huellas {'iguales' if iguales else 'distintas'}, "
       f"mensajes de la prueba vistos al entrenar: {fugas}")

campos = ("modelo_base", "datos", "lora", "entrenamiento", "licencia")
faltan = [c for c in campos if c not in ficha]
anotar("entrenamiento", not faltan,
       f"falta en la ficha: {', '.join(faltan)}" if faltan else "ficha completa")

base = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
modelo = PeftModel.from_pretrained(base, str(adaptador))
ahora = aciertos(modelo, prueba)
if config["anterior"]:
    modelo.load_adapter(str(ruta_de(config["anterior"])), adapter_name="anterior")
    modelo.set_adapter("anterior")
    antes = aciertos(modelo, prueba)
else:
    with modelo.disable_adapter():
        antes = aciertos(modelo, prueba)
anotar("tarea", sum(ahora) >= minimo, f"{sum(ahora)}/{len(prueba)} en la prueba")
perdidos = sum(a and not n for a, n in zip(antes, ahora))
anotar("regresiones", not perdidos,
       f"aciertos de la versión anterior que ahora fallan: {perdidos}")

cliente = OpenAI()
tokens_entrada = tokens_salida = bien = 0
for fila in prueba:
    r = cliente.responses.create(
        model="gpt-6-luna", instructions=INSTRUCCION,
        input=fila["prompt"][1]["content"], reasoning={"effort": "none"})
    tokens_entrada += r.usage.input_tokens
    tokens_salida += r.usage.output_tokens
    bien += r.output_text.strip() == fila["completion"][0]["content"]
# USD por millón de tokens de gpt-6-luna: 0,10 de entrada y 0,50 de salida
por_mensaje = (tokens_entrada * 0.10 + tokens_salida * 0.50) / 1e6 / len(prueba)
al_anio = por_mensaje * config["mensajes_al_dia"] * 365
anotar("coste", bien >= minimo,
       f"de reserva, gpt-6-luna: {bien}/{len(prueba)} por {al_anio:.2f} USD al año")

try:
    Peticion(texto="x" * 30_000)
    limite = False
except ValidationError:
    limite = True
volver = not config["anterior"] or (
    ruta_de(config["anterior"]) / "adapter_model.safetensors").exists()
publicado = date.fromisoformat(config["publicado"])
revision = date.fromisoformat(config["proxima_revision"])
atendido = bool(config["responsable"]) and 0 < (revision - publicado).days <= 90
anotar("servicio", limite and volver and atendido,
       f"límite {'sí' if limite else 'no'}, vuelta atrás {'sí' if volver else 'no'}, "
       f"revisión el {config['proxima_revision']} a cargo de {config['responsable']}")

veredicto = "Se puede publicar." if all(resultados) else "Todavía no se publica."
print(f"\n{sum(resultados)} de {len(resultados)}. {veredicto}")
