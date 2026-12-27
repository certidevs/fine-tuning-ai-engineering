"""Evaluador con informe: pieza lista para llevar.

Puntúa las predicciones de un clasificador contra las categorías esperadas,
perdonando mayúsculas, espacios y tildes, y escribe un informe en Markdown y
en JSON. El curso no lo da; llévalo a tu proyecto y cambia las categorías por
las tuyas.

    uv run python 01-fundamentos/plantillas/evaluador.py
"""

import json
import unicodedata
from collections import defaultdict
from pathlib import Path


def normalizar(texto: str) -> str:
    """Minúsculas, sin espacios exteriores ni tildes."""
    base = unicodedata.normalize("NFD", texto.strip().casefold())
    return "".join(caracter for caracter in base if unicodedata.category(caracter) != "Mn")


def evaluar(predicciones: list[dict]) -> dict:
    """Puntúa una lista de `{"esperada": ..., "salida": ...}`.

    Devuelve un diccionario con `total`, `aciertos`, `acierto` (fracción de
    0 a 1) y `por_categoria`, con el total y los aciertos de cada categoría
    esperada.
    """
    por_categoria = defaultdict(lambda: [0, 0])
    aciertos = 0
    for prediccion in predicciones:
        esperado = prediccion["esperada"]
        ok = int(normalizar(prediccion["salida"]) == normalizar(esperado))
        aciertos += ok
        por_categoria[esperado][0] += ok
        por_categoria[esperado][1] += 1
    total = len(predicciones)
    return {
        "total": total,
        "aciertos": aciertos,
        "acierto": aciertos / total if total else 0.0,
        "por_categoria": {
            categoria: {"aciertos": stats[0], "total": stats[1],
                        "acierto": stats[0] / stats[1]}
            for categoria, stats in sorted(por_categoria.items())
        },
    }


def informe(resultado: dict) -> str:
    """El informe en Markdown, listo para leer o para pegar en una issue."""
    lineas = [
        "# Informe de evaluación",
        "",
        f"Ejemplos evaluados: {resultado['total']}",
        f"Aciertos: {resultado['aciertos']}",
        f"Fracción de acierto: {resultado['acierto']:.3f}",
        "",
        "| Categoría | Aciertos | Total | Acierto |",
        "|---|---|---|---|",
    ]
    for categoria, cifras in resultado["por_categoria"].items():
        lineas.append(
            f"| {categoria} | {cifras['aciertos']} | {cifras['total']} "
            f"| {cifras['acierto']:.3f} |"
        )
    lineas.append("")
    lineas.append("La comparación ignora mayúsculas, espacios exteriores y tildes.")
    return "\n".join(lineas) + "\n"


def escribir_informe(resultado: dict, ruta_markdown: Path, ruta_json: Path) -> None:
    """Guarda el informe en Markdown y los números en JSON."""
    ruta_markdown.write_text(informe(resultado), encoding="utf-8")
    ruta_json.write_text(
        json.dumps(resultado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    import tempfile

    predicciones = [
        {"esperada": "devolucion", "salida": "devolucion"},
        {"esperada": "envio", "salida": "ENVÍO"},
        {"esperada": "garantia", "salida": "garantia, seguro"},
        {"esperada": "producto", "salida": " producto "},
        {"esperada": "cobro", "salida": "devolucion"},
    ]
    resultado = evaluar(predicciones)
    with tempfile.TemporaryDirectory(prefix="evaluador-") as temporal:
        ruta = Path(temporal)
        escribir_informe(resultado, ruta / "informe_evaluacion.md",
                         ruta / "informe_evaluacion.json")
        print(informe(resultado))
        print(f"Informe escrito en {ruta}/ (demo: carpeta temporal)")