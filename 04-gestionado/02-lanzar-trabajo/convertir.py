"""Código de la lección "Lanzar y seguir un trabajo de ajuste": convertir el conjunto.

El servicio de ajuste solo admite la forma `messages`; el conjunto del curso
lleva `prompt` y `completion` aparte. Este script convierte las dos partes a
`*_servicio.jsonl` junto a este fichero.

    uv run python convertir.py

No llama a ninguna API: el flujo de GitHub lo ejecuta.
"""

import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"


def convertir(nombre):
    """Escribe `nombre_servicio.jsonl` y devuelve cuántas líneas tiene."""
    filas = [json.loads(linea) for linea in
             (CONJUNTO / f"{nombre}.jsonl").read_text(encoding="utf-8").splitlines() if linea]
    destino = AQUI / f"{nombre}_servicio.jsonl"
    with open(destino, "w", encoding="utf-8") as salida:
        for fila in filas:
            conversacion = {"messages": fila["prompt"] + fila["completion"]}
            salida.write(json.dumps(conversacion, ensure_ascii=False) + "\n")
    print(f"{destino.name}: {len(filas)} líneas")
    return len(filas)


if __name__ == "__main__":
    for parte in ("entrenamiento", "validacion"):
        convertir(parte)
