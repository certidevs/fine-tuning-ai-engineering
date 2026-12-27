"""Código de la lección "Evaluar tu modelo ajustado".

Escribe el informe de una evaluación: la tabla de las cuatro alternativas, sus
fallos, las condiciones que hay que cumplir para publicar y la decisión, con
las huellas de los ficheros que hacen reproducible el resultado.

    uv run python evaluar.py                                   # el informe
    uv run python evaluar.py otra/comparacion.json             # con otra comparación
    uv run python evaluar.py huellas                           # solo las huellas
    uv run python evaluar.py --mutar 37                        # romper una respuesta

No descarga modelos ni llama a la API: lee `comparacion.json` de la lección 03
y las respuestas de sondas de `regresiones.json`. Por eso el flujo de GitHub lo
ejecuta entero. El informe se escribe aquí al lado y no se sube.
"""

import hashlib
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
# Las sondas las define la lección 02 de este módulo; en la lección del curso
# los dos ficheros están en la misma carpeta.
sys.path.insert(0, str(AQUI.parent / "02-regresiones"))
from regresiones import SONDAS, pasa  # noqa: E402

CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
ALTERNATIVAS = ("base", "con_ejemplos", "ajustado", "gpt-6-luna")
INFORME = AQUI / "informe-evaluacion.md"
COMPARACION = AQUI.parent / "03-comparar" / "comparacion.json"
REGRESIONES = AQUI / "regresiones.json"


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def acierto(real, dicha):
    return dicha in CATEGORIAS and dicha == real


def cargar(ruta=None):
    datos = json.loads(Path(ruta or COMPARACION).read_text(encoding="utf-8"))
    casos = datos["casos"]
    if {c["real"] for c in casos} != set(CATEGORIAS):
        sys.exit("La prueba debe tener mensajes de las cinco categorías")
    if set(datos["resultados"]) != set(ALTERNATIVAS):
        sys.exit("Falta una alternativa o sobra alguna")
    for nombre, r in datos["resultados"].items():
        if len(r["predicciones"]) != len(casos):
            sys.exit(f"{nombre}: no hay una respuesta por mensaje")
        fallos = [{**caso, "predicha": dicha}
                  for caso, dicha in zip(casos, r["predicciones"])
                  if not acierto(caso["real"], dicha)]
        if r["aciertos"] != len(casos) - len(fallos):
            sys.exit(f"{nombre}: el recuento guardado no coincide con las respuestas")
        if datos["fallos"][nombre] != fallos:
            sys.exit(f"{nombre}: la lista de fallos no coincide con las respuestas")
    return datos


def regresiones():
    """Las tareas que pasaba el de partida y ya no pasa el ajustado."""
    respuestas = json.loads(REGRESIONES.read_text(encoding="utf-8"))
    perdidas = []
    for posicion, (nombre, _, _, esperado) in enumerate(SONDAS):
        antes = pasa(nombre, esperado, respuestas["partida"]["sondas"][posicion])
        despues = pasa(nombre, esperado, respuestas["ajustado"]["sondas"][posicion])
        if antes and not despues:
            perdidas.append(nombre)
    return perdidas


def condiciones(datos):
    total = len(datos["casos"])
    resultados = datos["resultados"]
    ajustado = resultados["ajustado"]["aciertos"]
    sin_entrenar = max(r["aciertos"] for n, r in resultados.items() if n != "ajustado")
    garantias = sum(f["real"] == "garantia" for f in datos["fallos"]["ajustado"])
    ventaja = ajustado - sin_entrenar
    return [
        ("mensajes de prueba", "100 o más", total, total >= 100),
        ("aciertos del ajustado", "90 % o más", f"{100 * ajustado / total:.0f} %",
         ajustado >= 0.9 * total),
        ("garantías mal repartidas", "ninguna", garantias, garantias == 0),
        ("ventaja sobre no entrenar", "1 o más", ventaja, ventaja >= 1),
        ("tareas que deja de hacer", "ninguna", len(regresiones()), not regresiones()),
    ]


def tabla_resultados(datos):
    total = len(datos["casos"])
    filas = [f"| {'alternativa':<12} | aciertos | {f's/{total}':>5} | céntimos |    MiB |",
             "|--------------|---------:|------:|---------:|-------:|"]
    for nombre in ALTERNATIVAS:
        r = datos["resultados"][nombre]
        memoria = datos["huella"]["memoria_mib"][nombre]
        mib = f"{memoria:.0f}" if memoria else "remoto"
        aciertos = f"{r['aciertos']}/{total}"
        filas.append(f"| {nombre:<12} | {aciertos:>8} | {r['segundos']:>5.1f} "
                     f"| {r.get('coste_centimos', 0):>8.3f} | {mib:>6} |")
    return filas


def tabla_condiciones(datos):
    lista = condiciones(datos)
    filas = [f"| {'condición':<25} | exigido    | medido | cumple |",
             "|---------------------------|------------|-------:|--------|"]
    for nombre, exigido, medido, cumple in lista:
        filas.append(f"| {nombre:<25} | {exigido:<10} | {medido!s:>6} "
                     f"| {'sí' if cumple else 'no':<6} |")
    publicar = all(cumple for *_, cumple in lista)
    decision = "publicar" if publicar else "no publicar todavía"
    return filas, decision


def huellas(datos):
    h = datos["huella"]
    return [
        f"modelo         {h['modelo']}, revisión {h['revision'][:12]}",
        f"adaptador      {h['adaptador_sha256'][:12]}, rango {h['rango_lora']}",
        f"entrenamiento  {h['entrenamiento_sha256'][:12]}",
        f"prueba         {h['prueba_sha256'][:12]}",
        f"comparar.py    {h['codigo_sha256'][:12]}",
        f"evaluar.py     {sha256(__file__)[:12]}",
    ]


def escribir_informe(datos):
    resultados = tabla_resultados(datos)
    exigencias, decision = tabla_condiciones(datos)
    fallos = [
        f"- {nombre}, caso {f['id']}: era {f['real']} y dijo {f['predicha']}"
        for nombre in ALTERNATIVAS for f in datos["fallos"][nombre]
    ]
    lineas = [
        "# Evaluación del clasificador de Brújula", "",
        *resultados, "",
        "## Fallos", "", *fallos, "",
        "## Decisión", "", *exigencias, "",
        f"Decisión: {decision}.", "",
        "## Lo que no se ha medido", "",
        "- El reparto real de categorías y los mensajes con dos motivos.",
        "- Varias peticiones a la vez y la carga del modelo en frío.",
        "- El coste del equipo, la electricidad y el mantenimiento.", "",
        "## Huellas", "", "```text", *huellas(datos), "```",
    ]
    INFORME.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(*resultados, "", *exigencias, "", f"Decisión: {decision}", sep="\n")
    print(f"Informe completo en {INFORME}")


def mutar(datos, mensaje):
    """Borra una respuesta y comprueba si el evaluador lo nota."""
    casos = datos["casos"]
    numeros = [caso["id"].split("-")[-1].lstrip("0") for caso in casos]
    if mensaje not in numeros:
        sys.exit(f"No hay ningún mensaje {mensaje} en la prueba")
    buenas = datos["resultados"]["ajustado"]["predicciones"]
    rotas = buenas.copy()
    rotas[numeros.index(mensaje)] = ""
    reales = [caso["real"] for caso in casos]

    def perdona(real, dicha):
        return not dicha or acierto(real, dicha)

    print(f"respuesta del mensaje {mensaje} borrada")
    reglas = [("del informe", acierto), ("que perdona el vacío", perdona)]
    for nombre, regla in reglas:
        antes = sum(map(regla, reales, buenas))
        despues = sum(map(regla, reales, rotas))
        nota = "lo nota" if despues < antes else "no lo nota"
        print(f"evaluador {nombre:<22}{antes} antes, {despues} después: {nota}")


if __name__ == "__main__":
    argumentos = sys.argv[1:]
    if argumentos[:1] == ["huellas"]:
        print(*huellas(cargar()), sep="\n")
    elif argumentos[:1] == ["--mutar"]:
        mutar(cargar(), argumentos[1])
    else:
        escribir_informe(cargar(*argumentos[:1]))