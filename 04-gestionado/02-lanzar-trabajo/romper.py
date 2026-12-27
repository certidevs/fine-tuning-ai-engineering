"""Código de la lección "Lanzar y seguir un trabajo de ajuste": un fichero roto a propósito.

Escribe `roto.jsonl` con cinco líneas que el revisor debe señalar: una que no
es JSON, una con las claves del curso, una con los turnos al revés, una con un
mensaje vacío y una con una categoría que no existe.

    uv run python romper.py
    uv run python revisar.py roto.jsonl

No llama a ninguna API: el flujo de GitHub ejecuta las dos órdenes.
"""

import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent

cliente = {"role": "user", "content": "¿Cuándo llega mi pedido?"}
modelo = {"role": "assistant", "content": "envio"}
casos = [
    "esto no es JSON",
    json.dumps({"prompt": cliente["content"], "completion": "envio"}),
    json.dumps({"messages": [modelo, cliente]}),
    json.dumps({"messages": [cliente, {"role": "assistant", "content": ""}]}),
    json.dumps({"messages": [cliente, {"role": "assistant", "content": "envíos"}]}),
]

destino = AQUI / "roto.jsonl"
with open(destino, "w", encoding="utf-8") as fichero:
    fichero.write("\n".join(casos) + "\n")
print(f"{destino.name}: {len(casos)} líneas rotas")
