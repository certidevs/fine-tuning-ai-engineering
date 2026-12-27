"""Código de la lección "Ajuste supervisado, por refuerzo y destilación".

Muestra en disco la forma de un ejemplo supervisado real y de un par de
preferencias redactado a mano.
"""

import csv
import json
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"

with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
    mensajes = {fila["mensaje_id"]: fila for fila in csv.DictReader(fichero)}

m_envio = mensajes["2"]
supervisado = {
    "prompt": m_envio["texto"],
    "completion": m_envio["categoria"],
}
print("SUPERVISADO (dato real):")
print(json.dumps(supervisado, ensure_ascii=False, indent=2))

# Par didáctico redactado a mano, no generado por un modelo
preferencias = {
    "prompt": mensajes["25"]["texto"],
    "chosen": "No se admite devolver camisetas térmicas con el envoltorio abierto.",
    "rejected": "Sí, si no la has usado puedes devolverla sin problema.",
}
print("\nPREFERENCIAS (ejemplo redactado):")
print(json.dumps(preferencias, ensure_ascii=False, indent=2))