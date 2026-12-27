"""Descarga los datos de Brújula y los deja en esta carpeta.

Uso, desde la carpeta del repositorio:

    uv run python datos/descargar.py

Baja asistente.zip, lo descomprime y copia dentro de esta carpeta los datos
del asistente (mensajes, catálogo, políticas, ...). Si ya están descargados,
no vuelve a bajar nada. Los módulos del curso que aún no están publicados
usarán ficheros que ya trae el zip.
"""

import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.certidevs.com/downloads/1866af1a10f4225e/asistente.zip"
AQUI = Path(__file__).resolve().parent
ZIP = AQUI / "asistente.zip"
# Ficheros que usan los módulos publicados; el resto del zip queda descargado.
FICHEROS = [
    "mensajes.csv",
    "productos.csv",
    "politicas/devoluciones.md",
]


def descargar() -> None:
    if ZIP.exists():
        print(f"Ya está descargado: {ZIP.name}")
        return
    print("Descargando asistente.zip...")
    with urllib.request.urlopen(URL) as respuesta, ZIP.open("wb") as destino:
        shutil.copyfileobj(respuesta, destino)


def descomprimir() -> None:
    with tempfile.TemporaryDirectory() as temporal:
        with zipfile.ZipFile(ZIP) as archivo:
            archivo.extractall(temporal)
        origen = Path(temporal) / "asistente"
        if not origen.is_dir():
            sys.exit("El zip no contiene la carpeta asistente: revisa la descarga.")
        datos = origen / "datos"
        for fichero in sorted(datos.rglob("*")):
            if fichero.is_file():
                destino = AQUI / fichero.relative_to(datos)
                destino.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(fichero, destino)
                print(f"  {destino.relative_to(AQUI.parent)}")
        leeme = origen / "LEEME.txt"
        if leeme.exists():
            shutil.copyfile(leeme, AQUI / "LEEME.txt")


def comprobar() -> None:
    faltan = [nombre for nombre in FICHEROS if not (AQUI / nombre).exists()]
    if faltan:
        sys.exit("Faltan ficheros de datos: " + ", ".join(faltan))
    print(f"Listo: datos en {AQUI.relative_to(AQUI.parent)}/")


if __name__ == "__main__":
    descargar()
    descomprimir()
    comprobar()