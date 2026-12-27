"""Código de la lección "Lanzar y seguir un trabajo de ajuste": lanzar una sola vez.

Cada creación de trabajo se factura, así que antes de lanzar se comprueba si
ese mismo fichero con esos mismos ajustes ya está en marcha. La huella va en el
`suffix` y se busca en la lista de trabajos del servicio.

    uv run uvicorn servidor_falso:app --port 8799 &
    uv run python convertir.py
    uv run python lanzar.py
    uv run python lanzar.py       # la segunda lo encuentra y no lo repite

Habla con el servicio de mentira de `servidor_falso.py`: no gasta nada ni
necesita clave. El flujo de GitHub lo ejecuta dos veces seguidas.
"""

import hashlib
import json
import sys
from pathlib import Path

from together import Together

cliente = Together(api_key="clave-falsa", base_url="http://127.0.0.1:8799")

AQUI = Path(__file__).resolve().parent
FICHERO = "file-de-ejemplo"
AJUSTES = {"model": "Qwen/Qwen3.5-4B", "n_epochs": 3, "train_on_inputs": "auto"}


def huella(datos: bytes, ajustes: dict) -> str:
    """Los ocho primeros caracteres del SHA-256 de los datos y los ajustes."""
    return hashlib.sha256(datos + json.dumps(ajustes, sort_keys=True).encode()).hexdigest()[:8]


def main():
    datos = (AQUI / "entrenamiento_servicio.jsonl").read_bytes()
    sufijo = f"brujula-{huella(datos, AJUSTES)}"

    for trabajo in cliente.fine_tuning.list().data:
        if trabajo.suffix == sufijo and trabajo.status not in ("error", "cancelled"):
            print(f"{sufijo} ya está lanzado: {trabajo.id} ({trabajo.status}). No lo repito.")
            return

    trabajo = cliente.fine_tuning.create(training_file=FICHERO, suffix=sufijo, **AJUSTES)
    print(f"{sufijo} lanzado como {trabajo.id}")


if __name__ == "__main__":
    main()
