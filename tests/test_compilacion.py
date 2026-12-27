"""Todo el código del repositorio compila, sin ejecutarlo.

Cubre los scripts pesados (descargan modelos), los de API y los enunciados de
las prácticas, que el flujo no puede ejecutar pero sí comprobar.
"""

import json

from conftest import RAIZ


def _ficheros(sufijo):
    for ruta in sorted(RAIZ.rglob(f"*{sufijo}")):
        if ".venv" in ruta.parts:
            continue
        yield ruta


def test_los_scripts_compilan():
    encontrados = 0
    for ruta in _ficheros(".py"):
        compile(ruta.read_text(encoding="utf-8"), str(ruta), "exec")
        encontrados += 1
    assert encontrados >= 25, f"Solo hay {encontrados} scripts; revisa el repositorio"


def test_los_cuadernos_compilan():
    encontrados = 0
    for ruta in _ficheros(".ipynb"):
        cuaderno = json.loads(ruta.read_text(encoding="utf-8"))
        for numero, celda in enumerate(cuaderno["cells"], 1):
            if celda["cell_type"] != "code":
                continue
            compile("".join(celda["source"]), f"{ruta} celda {numero}", "exec")
            encontrados += 1
    assert encontrados >= 5, f"Solo hay {encontrados} celdas de código; revisa"