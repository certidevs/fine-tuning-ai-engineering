"""Código de la lección "De dónde salen los ejemplos: registros, personas expertas y datos sintéticos".

Genera variantes de los treinta mensajes de trabajo con gpt-6-luna. Hace
llamadas a la API y gasta saldo; copia .env.example como .env y pon tu clave.

    uv run python generar_sinteticos.py --muestra    # 4 variantes de una semilla
    uv run python generar_sinteticos.py              # la tanda completa (30 llamadas)
    uv run python generar_sinteticos.py --resumen    # lee la medición guardada

El flujo de GitHub no llama a la API: las pruebas ejecutan este script con un
cliente falso de respuestas escritas a mano.
"""

import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

AQUI = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"

CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
MODELO = "gpt-6-luna"


def leer_mensajes():
    with open(DATOS / "mensajes.csv", encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def limpiar(texto):
    patron = r"\bpedido(?:\s+(?:es|n[.º°o]*|número|num\.?))?\s*#?\s*\d{3,}\b"
    def reemplazar(coincidencia):
        return "Pedido" if coincidencia.group(0)[0].isupper() else "pedido"

    return re.sub(patron, reemplazar, texto, flags=re.IGNORECASE)


def generar(cliente, fila, cantidad):
    texto = limpiar(fila["texto"])
    instruccion = (
        f"Escribe exactamente {cantidad} mensajes breves para esta categoría: "
        f"{fila['categoria']}. Cambia el tono y la forma, sin cambiar la intención. "
        "No inventes nombres, contactos, direcciones ni números. Devuelve JSON con "
        "una clave ejemplos y una lista de objetos con la clave texto."
    )
    respuesta = cliente.responses.create(
        model=MODELO,
        input=[
            {"role": "system", "content": instruccion},
            {"role": "user", "content": texto},
        ],
        text={"format": {"type": "json_object"}},
        max_output_tokens=6000,
    )
    if respuesta.status != "completed":
        raise RuntimeError(f"La respuesta no terminó: {respuesta.status}")
    objeto = json.loads(respuesta.output_text)
    salida = objeto.get("ejemplos") if isinstance(objeto, dict) else None
    if not isinstance(salida, list):
        raise ValueError("La respuesta JSON no contiene una lista de ejemplos")
    if len(salida) != cantidad:
        raise ValueError(f"Se pidieron {cantidad} mensajes y llegaron {len(salida)}")
    filas = []
    for ejemplo in salida:
        texto = limpiar(ejemplo["texto"].strip())
        if not texto or len(texto) > 240:
            raise ValueError("La respuesta trae un mensaje vacío o de más de 240 caracteres")
        filas.append({
            "origen_id": fila["mensaje_id"],
            "categoria": fila["categoria"],
            "texto": texto,
        })
    return filas, respuesta.usage.input_tokens, respuesta.usage.output_tokens


def escribir_jsonl(ruta, filas):
    with open(ruta, "w", encoding="utf-8") as fichero:
        for fila in filas:
            fichero.write(json.dumps(fila, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--muestra", action="store_true")
    parser.add_argument("--resumen", action="store_true")
    argumentos = parser.parse_args()
    if argumentos.resumen:
        medicion = json.loads((AQUI / "medicion_generacion.json").read_text(encoding="utf-8"))
        print("Candidatas:", medicion["total"])
        for categoria in CATEGORIAS:
            print(f"{categoria}: {medicion['por_categoria'][categoria]}")
        print(f"Coste estimado: {medicion['usd']:.8f} USD")
        return
    mensajes = [fila for fila in leer_mensajes()
                if 1 <= int(fila["mensaje_id"]) <= 30]
    if argumentos.muestra:
        filas, _, _ = generar(OpenAI(), mensajes[0], 4)
        escribir_jsonl(AQUI / "muestra_variantes.jsonl", filas)
        print("Candidatos guardados:", len(filas))
        for fila in filas:
            print(f"{fila['categoria']}: {fila['texto']}")
        return
    por_categoria = defaultdict(list)
    for fila in mensajes:
        por_categoria[fila["categoria"]].append(fila)
    cuotas = {}
    for semillas in por_categoria.values():
        base, resto = divmod(80, len(semillas))
        for indice, fila in enumerate(semillas):
            cuotas[fila["mensaje_id"]] = base + (indice < resto)
    cliente = OpenAI()
    candidatas = []
    tokens_entrada = 0
    tokens_salida = 0
    for fila in mensajes:
        filas, entrada, salida = generar(cliente, fila, cuotas[fila["mensaje_id"]])
        candidatas.extend(filas)
        tokens_entrada += entrada
        tokens_salida += salida
    recuento = Counter(fila["categoria"] for fila in candidatas)
    if len(candidatas) != 400 or any(recuento[c] != 80 for c in CATEGORIAS):
        raise ValueError("La generación no produjo 80 candidatas por categoría")
    escribir_jsonl(AQUI / "variantes_candidatas.jsonl", candidatas)
    muestra = []
    leidas = Counter()
    for fila in candidatas:
        if leidas[fila["categoria"]] < 4:
            muestra.append(fila)
            leidas[fila["categoria"]] += 1
    (AQUI / "revision_muestra.json").write_text(json.dumps({
        "tamano": len(muestra),
        "por_categoria": {c: 4 for c in CATEGORIAS},
        "revision_humana": False,
        "estado": "pendiente",
        "items": muestra,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    usd = tokens_entrada * 0.10 / 1_000_000 + tokens_salida * 0.50 / 1_000_000
    (AQUI / "medicion_generacion.json").write_text(json.dumps({
        "total": len(candidatas),
        "por_categoria": dict(recuento),
        "tokens_entrada": tokens_entrada,
        "tokens_salida": tokens_salida,
        "usd": usd,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Candidatas:", len(candidatas))
    for categoria in CATEGORIAS:
        print(f"{categoria}: {recuento[categoria]}")
    print(f"Coste estimado: {usd:.8f} USD")


if __name__ == "__main__":
    load_dotenv()
    main()