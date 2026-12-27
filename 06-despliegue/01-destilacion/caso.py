"""Código de la lección "Destilar un modelo grande en uno pequeño": el mensaje que ninguno ha visto.

Busca los mensajes donde el profesor y la persona discrepan, coge de cada uno
otro mensaje del mismo origen que no se usó al entrenar y compara lo que dicen
los dos adaptadores. Es la prueba de que el adaptado no memorizó la etiqueta.

    uv run python caso.py

Descarga Qwen/Qwen3.5-0.8B y trabaja en la CPU: no gasta API, pero tarda. El
flujo de GitHub no lo ejecuta; comprueba que compila. Necesita los `destilado.jsonl`
y `personas.jsonl` que escribe `profesor.py`.
"""

from pathlib import Path

from medir import AQUI, CONJUNTO, cargar, leer, responder

destilado = leer(AQUI / "destilado.jsonl")
personas = leer(AQUI / "personas.jsonl")
casos = {d["origen_id"] for d, p in zip(destilado, personas)
         if d["completion"] != p["completion"]}
usadas = {fila["id"] for fila in destilado}
nuevas = [f for f in leer(CONJUNTO / "entrenamiento.jsonl")
          if f["origen_id"] in casos and f["id"] not in usadas]

modelo = cargar()
dichas = {}
for nombre in ("personas", "destilado"):
    modelo.set_adapter(nombre)
    dichas[nombre] = responder(modelo, nuevas)

print(f"{'personas':<12}{'destilado':<12}mensaje que ninguno ha visto")
for fila, p, d in zip(nuevas, dichas["personas"], dichas["destilado"]):
    print(f"{p:<12}{d:<12}{fila['prompt'][1]['content'][:66]}")
