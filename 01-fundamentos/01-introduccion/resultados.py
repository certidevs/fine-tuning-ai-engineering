"""Código de la lección "Qué es el ajuste fino y qué cambia en el modelo".

Lee la evidencia que guardó ajustar.py y muestra cada parte del
experimento: resumen, comparacion, prueba y precio.
"""

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
datos = json.loads((AQUI / "salida" / "resultado.json").read_text(encoding="utf-8"))
parte = sys.argv[1]
if parte == "resumen":
    total = datos["parametros_base"] + datos["parametros_lora"]
    porcentaje = 100 * datos["parametros_lora"] / total
    print(f"Entrenamiento: {datos['filas_entrenamiento']} mensajes | 3 épocas | CPU")
    print(f"Parámetros base congelados: {datos['parametros_base']:,}")
    print(f"Parámetros LoRA entrenables: {datos['parametros_lora']:,} ({porcentaje:.2f} %)")
    print(f"Pesos base en disco: {datos['tamano_base'] / 1e9:.2f} GB")
    print(f"Adaptador LoRA en disco: {datos['tamano_adaptador'] / 1e6:.2f} MB")
elif parte == "comparacion":
    caso = datos["misma_consulta"]
    print("Mensaje:", caso["texto"])
    print("Categoría esperada:", caso["categoria"])
    print("Base:", caso["base"].replace("\n", " "))
    print("Ajustado:", caso["lora"])
elif parte == "prueba":
    print(f"Base: {datos['aciertos_base']}/{datos['filas_prueba']}")
    print(f"LoRA: {datos['aciertos_lora']}/{datos['filas_prueba']}")
    for fila in datos["predicciones"]:
        marca = "OK" if fila["lora"].lower() == fila["esperada"] else "FALLO"
        print(
            f"  {fila['id']:>2} esperada={fila['esperada']:<10}"
            f" lora={fila['lora']:<12} {marca}"
        )
elif parte == "precio":
    print("Pregunta:", datos["precio"]["pregunta"])
    print("Base:", datos["precio"]["base"].replace("\n", " "))
    print("Ajustado:", datos["precio"]["lora"])