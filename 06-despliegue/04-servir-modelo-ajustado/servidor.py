"""Código de la lección "Servir tu modelo ajustado": el servicio.

Un servicio FastAPI con dos rutas: `GET /salud` dice si está en marcha y
`POST /chat` recibe un texto y devuelve la categoría y la versión del modelo.
Qué adaptador carga lo decide `configuracion.json`, que se lee al arrancar. La
versión va en una cabecera, `X-Version-Modelo`, y una respuesta fuera de la
lista de categorías se contesta con 502 en vez de inventarse una.

Arráncalo y apunta el PID para poder cerrarlo después:

    uv run uvicorn servidor:app --app-dir 06-despliegue/04-servir-modelo-ajustado --port 8321
    echo $!

Necesita el adaptador que apunta `configuracion.json` y descarga el modelo en la
CPU: no gasta API, pero tarda al arrancar. El flujo de GitHub no lo ejecuta;
comprueba que compila.
"""

import json
import threading
from contextlib import asynccontextmanager
from pathlib import Path

import torch
from fastapi import FastAPI, HTTPException, Request
from huggingface_hub.utils import logging as avisos_hub
from peft import PeftModel
from pydantic import BaseModel, Field
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import logging

avisos_hub.set_verbosity_error()
logging.set_verbosity_error()
logging.disable_progress_bar()
torch.set_num_threads(6)

AQUI = Path(__file__).resolve().parent
NOMBRE = "Qwen/Qwen3.5-0.8B"
CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
INSTRUCCION = (
    "Clasifica el mensaje de cliente de Brújula. Devuelve solo una categoría: "
    "devolucion, envio, garantia, producto o cobro.")
cerrojo = threading.Lock()
estado = {}


@asynccontextmanager
async def arranque(app):
    with open(AQUI / "configuracion.json", encoding="utf-8") as fichero:
        config = json.load(fichero)
    modelo = AutoModelForCausalLM.from_pretrained(NOMBRE, dtype=torch.float32)
    if config["adaptador"]:
        adaptador = Path(config["adaptador"])
        modelo = PeftModel.from_pretrained(
            modelo, str(adaptador if adaptador.is_absolute() else AQUI / adaptador))
    estado["modelo"] = modelo
    estado["tokenizador"] = AutoTokenizer.from_pretrained(NOMBRE)
    estado["version"] = config["version"]
    yield


app = FastAPI(lifespan=arranque)


class Peticion(BaseModel):
    texto: str = Field(min_length=1, max_length=2000)


@app.middleware("http")
async def marcar_version(peticion: Request, siguiente):
    respuesta = await siguiente(peticion)
    respuesta.headers["X-Version-Modelo"] = estado["version"]
    return respuesta


@app.get("/salud")
def salud():
    return {"estado": "ok", "version": estado["version"]}


@app.post("/chat")
def chat(peticion: Peticion):
    mensajes = [
        {"role": "system", "content": INSTRUCCION},
        {"role": "user", "content": peticion.texto},
    ]
    tokenizador = estado["tokenizador"]
    entrada = tokenizador.apply_chat_template(
        mensajes, add_generation_prompt=True, enable_thinking=False,
        return_dict=True, return_tensors="pt")
    with cerrojo, torch.inference_mode():
        salida = estado["modelo"].generate(
            **entrada, max_new_tokens=8, do_sample=False)
    nuevos = salida[0][entrada["input_ids"].shape[1]:]
    categoria = tokenizador.decode(nuevos, skip_special_tokens=True).strip()
    if categoria not in CATEGORIAS:
        raise HTTPException(502, f"Respuesta fuera de la lista: {categoria[:40]!r}")
    return {"categoria": categoria, "version": estado["version"]}
