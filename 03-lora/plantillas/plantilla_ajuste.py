"""Esqueleto de un entrenamiento reproducible.

Lleva a un proyecto propio la parte aburrida de toda corrida de ajuste:
juntar los hiperparámetros en un sitio, apuntar las huellas de los ficheros de
datos, guardar la ficha del adaptador y contar cuánto tardó. No importa torch
ni peft al cargarse, así que se puede probar sin descargar modelos.

    from plantilla_ajuste import Ajuste, lanzar

    ajuste = Ajuste(modelo_base="Qwen/Qwen3.5-0.8B")
    lanzar(ajuste, {"train": "entrenamiento.jsonl", "validation": "validacion.jsonl"},
           destino="salida/ajuste-v1", entrenar=mi_entrenar)

`entrenar` es tu función de entrenamiento: recibe la configuración de LoRA y
de TRL ya hecha y devuelve cualquier objeto con `save_model(destino)`. Sin ese
argumento, `lanzar` escribe la ficha y no entrena, que es lo que hacen las
pruebas del repositorio.
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional


@dataclass(frozen=True)
class Ajuste:
    """Los números que definen una corrida de ajuste."""

    modelo_base: str
    r: int = 8
    lora_alpha: int = 16
    target_modules: str = "all-linear"
    epocas: int = 1
    lote: int = 8
    tasa: float = 1e-4
    semilla: int = 42

    def como_lora(self) -> dict:
        """Lo que va a LoraConfig, sin importar peft."""
        return {
            "r": self.r,
            "lora_alpha": self.lora_alpha,
            "target_modules": self.target_modules,
            "task_type": "CAUSAL_LM",
        }

    def como_entrenamiento(self) -> dict:
        """Lo que va a SFTConfig, sin importar trl."""
        return {
            "num_train_epochs": self.epocas,
            "per_device_train_batch_size": self.lote,
            "per_device_eval_batch_size": self.lote,
            "learning_rate": self.tasa,
            "seed": self.semilla,
        }

    def validar(self) -> None:
        """Falla con un mensaje claro si algún número no tiene sentido."""
        if not self.modelo_base:
            raise ValueError("Falta el modelo_base")
        if self.r <= 0:
            raise ValueError(f"El rango tiene que ser mayor que cero, va {self.r}")
        if self.lote <= 0:
            raise ValueError(f"El lote tiene que ser mayor que cero, va {self.lote}")
        if self.epocas <= 0:
            raise ValueError(f"Las épocas tienen que ser mayores que cero, van {self.epocas}")
        if self.tasa <= 0:
            raise ValueError(f"La tasa tiene que ser mayor que cero, va {self.tasa}")
        if self.semilla < 0:
            raise ValueError(f"La semilla no puede ser negativa, va {self.semilla}")


def huellas(rutas) -> dict:
    """SHA-256 de cada fichero, con el nombre tal como se lo pasaron."""
    return {nombre: hashlib.sha256(Path(ruta).read_bytes()).hexdigest()
            for nombre, ruta in rutas.items()}


def ficha(ajuste: Ajuste, rutas_datos, pasos: int, minutos: float) -> dict:
    """El diccionario que se guarda en ficha.json."""
    return {
        "modelo_base": ajuste.modelo_base,
        "lora": ajuste.como_lora(),
        "entrenamiento": {**ajuste.como_entrenamiento(), "pasos": pasos},
        "datos": huellas(rutas_datos),
        "minutos": round(minutos, 3),
    }


def lanzar(
    ajuste: Ajuste,
    rutas_datos: dict,
    destino,
    entrenar: Optional[Callable[..., object]] = None,
    pasos: int = 0,
    hora: Callable[[], float] = time.time,
):
    """Prepara la corrida, entrena si le dan `entrenar` y guarda la ficha.

    Devuelve la ficha tal cual se guarda en disco.
    """
    ajuste.validar()
    falta = [nombre for nombre, ruta in rutas_datos.items() if not Path(ruta).exists()]
    if falta:
        raise FileNotFoundError("Faltan ficheros de datos: " + ", ".join(sorted(falta)))
    inicio = hora()
    if entrenar is not None:
        modelo = entrenar(ajuste.como_lora(), ajuste.como_entrenamiento())
        destino = Path(destino)
        destino.mkdir(parents=True, exist_ok=True)
        modelo.save_model(str(destino))
    minutos = hora() - inicio
    documento = ficha(ajuste, rutas_datos, pasos, minutos)
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "ficha.json").write_text(
        json.dumps(documento, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return documento


def leer_ficha(destino) -> dict:
    """Lo que hay en ficha.json de una corrida ya hecha."""
    return json.loads((Path(destino) / "ficha.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datos", nargs="*", default=["entrenamiento.jsonl"],
                        help="ficheros JSONL de la corrida")
    parser.add_argument("--destino", default="salida/plantilla")
    args = parser.parse_args()
    rutas = {Path(nombre).name: nombre for nombre in args.datos}
    try:
        salida = lanzar(Ajuste(modelo_base="Qwen/Qwen3.5-0.8B"), rutas, args.destino)
    except FileNotFoundError as error:
        raise SystemExit(str(error))
    print(f"Ficha escrita en {args.destino}/ficha.json")
    print(f"Modelo de partida: {salida['modelo_base']}")
    print(f"LoRA: r={salida['lora']['r']} alpha={salida['lora']['lora_alpha']} "
          f"capas={salida['lora']['target_modules']}")
    print("Sin pasar `entrenar` no se entrena nada: solo queda la ficha.")