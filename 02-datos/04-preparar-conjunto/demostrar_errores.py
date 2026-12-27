"""Código de la lección "Preparar un conjunto de datos".

Crea una carpeta temporal, inyecta cuatro defectos en copias de los JSONL y
actualiza las huellas de esas copias, para que el comprobador rechace los
datos alterados. El conjunto preparado queda intacto.

    uv run python demostrar_errores.py
"""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer(ruta):
    return [json.loads(linea) for linea in
            Path(ruta).read_text(encoding="utf-8").splitlines()]


def escribir(ruta, filas):
    Path(ruta).write_text(
        "".join(json.dumps(fila, ensure_ascii=False) + "\n" for fila in filas),
        encoding="utf-8",
    )


def hash_archivo(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def main():
    with tempfile.TemporaryDirectory(prefix="errores-datos-") as temporal:
        raiz = Path(temporal)
        # Replica la profundidad de esta carpeta dentro del repositorio para
        # que las rutas de datos sigan funcionando en la copia.
        destino = raiz / "02-datos" / AQUI.name
        destino.mkdir(parents=True)
        shutil.copytree(DATOS, raiz / "datos")
        for nombre in ("comprobar.py", "manifiesto.json",
                       "entrenamiento.jsonl", "validacion.jsonl", "prueba.jsonl",
                       "ficha_conjunto.md"):
            shutil.copyfile(AQUI / nombre, destino / nombre)
        entrenamiento = leer(destino / "entrenamiento.jsonl")
        validacion = leer(destino / "validacion.jsonl")
        base_validacion = validacion[0]
        muestra_duplicada = next(
            ejemplo for ejemplo in entrenamiento
            if ejemplo["completion"][0]["content"] ==
            base_validacion["completion"][0]["content"]
        )
        duplicado = json.loads(json.dumps(muestra_duplicada))
        duplicado["id"] = "error-duplicado"
        # Mantiene el origen en validación para aislar el error de texto repetido.
        duplicado["origen_id"] = base_validacion["origen_id"]
        validacion.append(duplicado)
        invalido = json.loads(json.dumps(validacion[0]))
        invalido["id"] = "error-categoria"
        invalido["completion"][0]["content"] = "venta"
        invalido["prompt"][1]["content"] = "Una consulta única con categoría no permitida."
        validacion.append(invalido)
        largo = json.loads(json.dumps(validacion[1]))
        largo["id"] = "error-largo"
        largo["prompt"][1]["content"] = "mensaje " * 40
        validacion.append(largo)
        origen = json.loads(json.dumps(validacion[2]))
        origen["id"] = "error-origen"
        muestra_origen = next(
            ejemplo for ejemplo in entrenamiento
            if ejemplo["completion"][0]["content"] ==
            origen["completion"][0]["content"]
        )
        origen["origen_id"] = muestra_origen["origen_id"]
        origen["prompt"][1]["content"] = "Mensaje único para probar la separación por origen."
        validacion.append(origen)
        escribir(destino / "validacion.jsonl", validacion)
        manifiesto = json.loads((destino / "manifiesto.json").read_text(encoding="utf-8"))
        manifiesto["recuentos"]["validacion"] = len(validacion)
        manifiesto["salidas"]["validacion.jsonl"] = hash_archivo(
            destino / "validacion.jsonl"
        )
        (destino / "manifiesto.json").write_text(
            json.dumps(manifiesto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        proceso = subprocess.run(
            [sys.executable, str(destino / "comprobar.py")], cwd=destino,
            capture_output=True, text=True, check=False,
        )
        print(proceso.stdout, end="")
        print(f"Plantilla defectuosa: código {proceso.returncode}")
        if proceso.returncode != 1:
            raise SystemExit("El comprobador debía rechazar los cuatro defectos")


if __name__ == "__main__":
    main()
