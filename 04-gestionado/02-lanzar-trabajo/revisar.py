"""Código de la lección "Lanzar y seguir un trabajo de ajuste": tu propia revisión.

El servicio admite el formato `messages` y nada más; la comprobación del SDK no
mira el contenido. Este script exige esa forma y las categorías de la tienda, y
sale con 1 si alguna línea tiene problemas.

    uv run python revisar.py entrenamiento_servicio.jsonl

No llama a ninguna API. El flujo de GitHub lo ejecuta sobre el fichero
convertido y sobre uno roto a propósito.
"""

import json
import sys
from pathlib import Path

CATEGORIAS = {"devolucion", "envio", "garantia", "producto", "cobro"}


def problemas(linea):
    """Los fallos de una línea, en forma de frases para leer."""
    try:
        ejemplo = json.loads(linea)
    except json.JSONDecodeError:
        return ["no es JSON"]
    if not isinstance(ejemplo, dict) or list(ejemplo) != ["messages"]:
        claves = sorted(ejemplo) if isinstance(ejemplo, dict) else type(ejemplo).__name__
        return [f"solo se admite la clave messages, hay {claves}"]
    mensajes = ejemplo["messages"]
    roles = [m.get("role") for m in mensajes]
    turnos = roles[1:] if roles[:1] == ["system"] else roles
    errores = []
    if not turnos or turnos != ["user", "assistant"] * (len(turnos) // 2):
        errores.append(f"roles en mal orden: {roles}")
    if any(not str(m.get("content", "")).strip() for m in mensajes):
        errores.append("hay un mensaje vacío")
    elif roles[-1:] == ["assistant"] and mensajes[-1]["content"] not in CATEGORIAS:
        errores.append(f"categoría desconocida: {mensajes[-1]['content']!r}")
    return errores


def revisar(ruta):
    """Imprime los problemas de cada línea y devuelve cuántas líneas fallan."""
    lineas = Path(ruta).read_text(encoding="utf-8").splitlines()
    fallidas = 0
    for numero, linea in enumerate(lineas, 1):
        errores = problemas(linea)
        fallidas += bool(errores)
        if errores and fallidas <= 5:
            print(f"  línea {numero}: {' y '.join(errores)}")
    print(f"{ruta}: {len(lineas)} líneas, {fallidas} con problemas")
    return fallidas


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python revisar.py <fichero.jsonl>")
    sys.exit(1 if revisar(sys.argv[1]) else 0)
