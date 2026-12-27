"""Código de la lección "Servir el modelo: en local y en un servicio". Cuánto pesa cada cosa.

Lista los ficheros de la carpeta del adaptador y de la del modelo fusionado, con
su tamaño, para ver qué se sube y qué se copia al desplegar.

    uv run python tamanos.py

No descarga nada ni llama a la API, pero necesita las dos carpetas que dejan
`fusionar.py` y la lección 04 del módulo 03.
"""

from pathlib import Path

AQUI = Path(__file__).resolve().parent
ADAPTADOR = AQUI.parents[1] / "03-lora" / "04-primer-ajuste" / "salida" / "ajuste-v1"

for carpeta in (ADAPTADOR, AQUI / "salida" / "fusionado"):
    if not carpeta.is_dir():
        print(f"{carpeta.name}: falta, ejecuta antes el programa que la crea")
        continue
    print(carpeta)
    for fichero in sorted(carpeta.iterdir()):
        megas = fichero.stat().st_size / 1e6
        if megas >= 0.1:
            print(f"{megas:9.1f} MB  {fichero.name}")
