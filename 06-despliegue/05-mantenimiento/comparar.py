"""Código de la lección "Reentrenar: cuándo y con qué datos". Comparar la versión nueva con la vieja.

Mide las dos versiones del adaptador sobre tres pruebas: la prueba de siempre,
la validación y los diez mensajes de bicicletas que se apartaron y que ninguna
versión ha visto al entrenar.

    uv run python comparar.py

Necesita los dos adaptadores, el de la lección 04 del módulo 03 y el que crea
`reentrenar.py`. Descarga el modelo y trabaja en la CPU: no gasta API, pero
tarda. El flujo de GitHub no lo ejecuta; comprueba que compila.
"""

from modelo import ADAPTADOR, CONJUNTO, AQUI, cargar, fallos, leer_csv, leer_jsonl

pruebas = {
    "prueba": leer_jsonl(CONJUNTO / "prueba.jsonl"),
    "validación": leer_jsonl(CONJUNTO / "validacion.jsonl"),
    "bicis nuevas": leer_csv(AQUI / "bicis-prueba.csv"),
}
aciertos = {}
for version, carpeta in (("v1", ADAPTADOR), ("v2", AQUI / "salida" / "ajuste-v2")):
    modelo = cargar(carpeta)
    for nombre, filas in pruebas.items():
        aciertos[nombre, version] = len(filas) - len(fallos(modelo, filas))
    del modelo

print(f"{'':<14}{'ajuste-v1':>10}{'ajuste-v2':>11}")
for nombre, filas in pruebas.items():
    celdas = [f"{aciertos[nombre, v]}/{len(filas)}" for v in ("v1", "v2")]
    print(f"{nombre:<14}{celdas[0]:>10}{celdas[1]:>11}")
