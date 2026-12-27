"""Código de la lección "Lista de comprobación antes de producción": el contrato de la entrada.

El límite de texto vive en un fichero aparte, para que el servicio y la revisión
usen el mismo número. Lo lee de `produccion.json`, que se revisa como el código.

    uv run python contrato.py

No descarga nada ni llama a la API: el flujo de GitHub lo ejecuta.
"""

import json
from pathlib import Path

from pydantic import BaseModel, Field

AQUI = Path(__file__).resolve().parent

with open(AQUI / "produccion.json", encoding="utf-8") as fichero:
    MAXIMO = json.load(fichero)["maximo_caracteres"]


class Peticion(BaseModel):
    texto: str = Field(min_length=1, max_length=MAXIMO)


if __name__ == "__main__":
    from pydantic import ValidationError

    aceptada = Peticion(texto="Me han cobrado dos veces el mismo pedido.")
    print(f"Acepta {len(aceptada.texto)} caracteres, con un máximo de {MAXIMO}")
    for texto, nota in (("", "vacía"), ("x" * (MAXIMO + 1), "demasiado larga")):
        try:
            Peticion(texto=texto)
        except ValidationError as error:
            print(f"Rechaza la {nota}: {error.errors()[0]['msg']}")
        else:
            raise SystemExit(f"Debería rechazar la entrada {nota}")
