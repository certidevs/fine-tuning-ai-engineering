"""Código de la lección "Lanzar y seguir un trabajo de ajuste": la comprobación del SDK.

Ejecita la comprobación local que trae el SDK de Together sobre un fichero
JSONL: mira que sea UTF-8, que cada línea sea un objeto JSON y que el tamaño y
el número de líneas estén dentro de los límites.

    uv run python comprobar_sdk.py                       # el conjunto de la lección 04 del módulo 02
    uv run python comprobar_sdk.py otro.jsonl

No llama a ninguna API: es una comprobación en local. El flujo de GitHub lo
ejecuta con el fichero que prepara `02-datos/04-preparar-conjunto/`.
"""

import sys
from pathlib import Path

from together.lib.utils import check_file

AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"

nombre = sys.argv[1] if len(sys.argv) > 1 else str(CONJUNTO / "entrenamiento.jsonl")
informe = check_file(nombre)
for clave in ("is_check_passed", "message", "num_samples", "key_value"):
    print(f"{clave}: {informe[clave]}")
