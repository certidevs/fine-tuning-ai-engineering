"""Código de la lección "Servir el modelo: en local y en un servicio". Lo que tarda la primera petición.

Carga el modelo fusionado desde disco, cronometra la carga y contesta seis
mensajes: el primero lleva el arranque en frío y los otros cinco ya van
calientes.

    uv run python primera.py

Descarga y carga el modelo en la CPU: no gasta API, pero tarda. El flujo de
GitHub no lo ejecuta; comprueba que compila. Necesita `salida/fusionado`, que
crea `fusionar.py`.
"""

import statistics
import time
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM

from fusionar import leer, responder

AQUI = Path(__file__).resolve().parent
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"

prueba = leer(CONJUNTO / "prueba.jsonl")
inicio = time.perf_counter()
modelo = AutoModelForCausalLM.from_pretrained(
    str(AQUI / "salida" / "fusionado"), dtype=torch.float32)
print(f"Cargar el modelo:  {time.perf_counter() - inicio:6.2f} s")

tiempos = []
for fila in prueba[:6]:
    inicio = time.perf_counter()
    responder(modelo, [fila])
    tiempos.append(time.perf_counter() - inicio)

print(f"Primera petición:  {tiempos[0]:6.2f} s")
print(f"Siguientes cinco:  {statistics.median(tiempos[1:]):6.2f} s de mediana")
