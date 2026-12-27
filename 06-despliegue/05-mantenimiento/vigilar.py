"""Código de la lección "Reentrenar: cuándo y con qué datos". Vigilar la muestra semanal.

Cada semana alguien de atención al cliente corrige veinte mensajes. Aquí se
simula la llegada de un producto nuevo con treinta mensajes sobre bicicletas ya
etiquetados a mano, y se mira cuántos acierta el modelo cada semana sobre una
muestra de veinte. Por debajo de dieciocho aciertos, avisa.

    uv run python vigilar.py                     # el adaptador de la configuración
    uv run python vigilar.py salida/ajuste-v2    # otro adaptador

Descarga Qwen/Qwen3.5-0.8B y trabaja en la CPU: no gasta API, pero tarda. El
flujo de GitHub no lo ejecuta; comprueba que compila.
"""

import random
import sys

from modelo import ADAPTADOR, CONJUNTO, AQUI, cargar, fallos, leer_csv, leer_jsonl

adaptador = sys.argv[1] if len(sys.argv) > 1 else ADAPTADOR
bicis = leer_csv(AQUI / "bicis.csv")
de_siempre = leer_jsonl(CONJUNTO / "validacion.jsonl")
random.Random(7).shuffle(de_siempre)
semanas = {1: bicis[:2], 2: bicis[2:12], 3: bicis[12:]}

modelo = cargar(adaptador)
print(f"{'semana':<8}{'bicicletas':>11}{'aciertos':>10}")
for semana, nuevas in semanas.items():
    muestra = de_siempre[:20 - len(nuevas)] + nuevas
    mal = fallos(modelo, muestra)
    bien = len(muestra) - len(mal)
    aviso = "  <- avisa" if bien < 18 else ""
    print(f"{semana:<8}{len(nuevas):>8}/20{bien:>7}/20{aviso}")

print("\nFallos de la semana 3:")
for fila, dicha in mal:
    print(f"- {dicha}, era {fila['completion'][0]['content']}: "
          f"{fila['prompt'][1]['content']}")
