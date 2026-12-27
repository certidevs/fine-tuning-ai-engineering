"""Código de la lección "Servir tu modelo ajustado": el cliente que lo pide.

Manda los veinte mensajes de prueba al servicio, de una en una y todos a la vez,
y mide la mediana y el máximo de los tiempos, cuántas respuestas son válidas y
qué versiones ha contestado.

    uv run uvicorn servidor:app --app-dir 06-despliegue/04-servir-modelo-ajustado --port 8321 &
    uv run python 06-despliegue/04-servir-modelo-ajustado/cliente.py

Habla con un servicio en tu máquina, así que no gasta API, pero el servicio
tarda en cargar el modelo. El flujo de GitHub no lo ejecuta.
"""

import json
import statistics
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

AQUI = Path(__file__).resolve().parent
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
URL = "http://127.0.0.1:8321"

filas = [json.loads(linea) for linea in
         (CONJUNTO / "prueba.jsonl").read_text(encoding="utf-8").splitlines() if linea]
casos = [(f["prompt"][1]["content"], f["completion"][0]["content"])
         for f in filas] * 2


def pedir(caso):
    texto, esperada = caso
    inicio = time.perf_counter()
    r = httpx.post(f"{URL}/chat", json={"texto": texto}, timeout=600)
    ms = (time.perf_counter() - inicio) * 1000
    valida = r.status_code == 200
    acierto = valida and r.json()["categoria"] == esperada
    return ms, valida, acierto, r.headers["X-Version-Modelo"]


def medir(nombre, hilos):
    inicio = time.perf_counter()
    with ThreadPoolExecutor(max_workers=hilos) as grupo:
        resultados = list(grupo.map(pedir, casos))
    total = time.perf_counter() - inicio
    ms = [r[0] for r in resultados]
    print(f"{nombre:<10}{statistics.median(ms):8.0f}{max(ms):9.0f}"
          f"{total:10.1f}{sum(r[1] for r in resultados):8d}/{len(casos)}")
    return resultados


if __name__ == "__main__":
    print(httpx.get(f"{URL}/salud").json())
    print(f"{'':<10}{'mediana':>8}{'máximo':>9}{'total (s)':>10}{'válidas':>11}")
    seguidas = medir("de una", 1)
    juntas = medir("a la vez", len(casos))
    print(f"\nAciertos de una en una: {sum(r[2] for r in seguidas)}/{len(casos)}")
    print(f"Versiones vistas: {sorted({r[3] for r in seguidas + juntas})}")
