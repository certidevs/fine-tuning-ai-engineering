"""Ayudas para cargar los módulos de las lecciones desde las pruebas."""

import importlib.util
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def cargar_modulo(nombre: str, ruta: Path):
    """Importa el .py de `ruta` como un módulo llamado `nombre`."""
    sys.path.insert(0, str(ruta.parent))
    try:
        spec = importlib.util.spec_from_file_location(nombre, ruta)
        modulo = importlib.util.module_from_spec(spec)
        sys.modules[modulo.__name__] = modulo
        spec.loader.exec_module(modulo)
        return modulo
    finally:
        sys.path.pop(0)