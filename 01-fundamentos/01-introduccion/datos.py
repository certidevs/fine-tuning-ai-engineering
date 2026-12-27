"""Código de la lección "Qué es el ajuste fino y qué cambia en el modelo".

Recuenta los mensajes reales de Brújula, muestra el reparto de clases y
comprueba que la "Tienda Cabrales 3P" no está en el catálogo.
"""

import csv
from collections import Counter
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"

with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
    mensajes = list(csv.DictReader(fichero))
with open(DATOS / "productos.csv", encoding="utf-8") as fichero:
    productos = list(csv.DictReader(fichero))

print("Mensajes etiquetados:", len(mensajes))
print("Clases:", dict(Counter(fila["categoria"] for fila in mensajes)))
print("Reparto fijo:", len(mensajes[:30]), "entrenamiento /", len(mensajes[30:]), "prueba")
existe_3p = any("Cabrales 3P" in str(fila) for fila in productos)
print("Tienda Cabrales 3P en el catálogo:", existe_3p)