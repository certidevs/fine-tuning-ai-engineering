"""Código de la lección "Lista de comprobación antes de producción": añadir lo que falta a la ficha.

La ficha del adaptador no dice la licencia del modelo de partida, y sin ella el
punto de entrenamiento no pasa. Este script la añade y deja la ficha escrita,
para que se vea el cambio.

    uv run python anotar.py

No descarga nada ni llama a la API: el flujo de GitHub lo ejecuta. Escribe en la
ficha del adaptador de la lección 04 del módulo 03.
"""

import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RUTA = AQUI.parents[1] / "03-lora" / "04-primer-ajuste" / "salida" / "ajuste-v1" / "ficha.json"

if not RUTA.exists():
    raise SystemExit(f"Falta {RUTA}: ejecuta antes 03-lora/04-primer-ajuste/ajustar.py")

ficha = json.loads(RUTA.read_text(encoding="utf-8"))
ficha["licencia"] = (
    "Apache-2.0, https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE")
RUTA.write_text(json.dumps(ficha, indent=2) + "\n", encoding="utf-8")
print(RUTA.read_text(encoding="utf-8"))
