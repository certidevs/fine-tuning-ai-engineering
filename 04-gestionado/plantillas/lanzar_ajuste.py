"""Lanzador de trabajos de ajuste que no repite el mismo trabajo.

Cada creación de trabajo se factura, así que antes de lanzar hay que mirar si
ese mismo fichero con esos mismos ajustes ya está en marcha. Este fichero es la
parte que se puede probar sin red: la huella, la decisión de lanzar o no y el
juicio de las dos pérdidas. El servicio se le pasa por fuera.

    from lanzar_ajuste import plan, Trabajo

    decision = plan(datos, {"n_epochs": 3}, trabajos ya lanzados)
    if decision["lanzar"]:
        servicio.fine_tuning.create(training_file=..., suffix=decision["sufijo"], ...)

Se ejecuta solo con un fichero JSONL a la vista, sin llamar a nadie:

    uv run python 04-gestionado/plantillas/lanzar_ajuste.py datos.jsonl
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import dataclass
from typing import Iterable, Optional

# Un trabajo así ya no cuenta: se puede volver a lanzar.
TERMINADOS_MAL = ("error", "cancelled")


@dataclass(frozen=True)
class Trabajo:
    """Lo que hace falta saber de un trabajo ya lanzado."""

    id: str
    sufijo: str
    estado: str


def huella(datos: bytes, ajustes: dict) -> str:
    """Ocho caracteres del SHA-256 de los datos y de los ajustes."""
    if not datos:
        raise ValueError("sin datos: la huella no sirve para nada")
    if not ajustes:
        raise ValueError("sin ajustes: la huella no sirve para nada")
    mezcla = datos + json.dumps(ajustes, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(mezcla).hexdigest()[:8]


def sufijo(base: str, marca: str) -> str:
    """El `suffix` que se manda al servicio para poder encontrarlo después."""
    if not base:
        raise ValueError("sin base: el sufijo quedaría sin nombre")
    return f"{base}-{marca}"


def en_marcha(trabajos: Iterable[Trabajo], sufijo_buscado: str) -> Optional[Trabajo]:
    """El trabajo vivo con ese sufijo, o None si no hay ninguno."""
    for trabajo in trabajos:
        if trabajo.sufijo == sufijo_buscado and trabajo.estado not in TERMINADOS_MAL:
            return trabajo
    return None


def plan(datos: bytes, ajustes: dict, trabajos: Iterable[Trabajo], base: str = "brujula") -> dict:
    """Qué hay que hacer con estos datos y estos ajustes."""
    marca = huella(datos, ajustes)
    marcado = sufijo(base, marca)
    hallado = en_marcha(trabajos, marcado)
    return {
        "huella": marca,
        "sufijo": marcado,
        "lanzar": hallado is None,
        "encontrado": None if hallado is None else hallado.id,
    }


def curva(pasos, perdidas_validacion) -> dict:
    """Pérdida de validación por paso, como un diccionario ordenado."""
    if len(pasos) != len(perdidas_validacion):
        raise ValueError("longitudes distintas")
    return dict(zip(pasos, perdidas_validacion))


def decidir(perdidas: dict) -> tuple:
    """("memoriza", paso) o ("sigue", paso): dónde se queda el resultado.

    Con la pérdida de validación por paso. Si la más baja no es la del último
    paso, el modelo memoriza a partir de la buena y hay que quedarse antes.
    """
    if not perdidas:
        raise ValueError("sin pérdidas: no se puede decidir nada")
    ultimo = max(perdidas)
    mejor = min(perdidas, key=perdidas.get)
    if mejor != ultimo:
        return ("memoriza", mejor)
    return ("sigue", ultimo)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datos", help="fichero JSONL del entrenamiento, ya en el formato del servicio")
    parser.add_argument("--ajustes", default='{"n_epochs": 3}', help="JSON con los ajustes")
    args = parser.parse_args()
    try:
        ajustes = json.loads(args.ajustes)
        decision = plan(open(args.datos, "rb").read(), ajustes, [])
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
    print(f"huella: {decision['huella']}")
    print(f"sufijo: {decision['sufijo']}")
    print("Se lanza: sí" if decision["lanzar"] else f"Ya está lanzado: {decision['encontrado']}")
    print("Sin servicio a la vista: esta orden no llama a ninguna API.")