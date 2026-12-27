"""Código de la lección "Tu primer ajuste con LoRA": la referencia con el modelo grande.

Mide cuántos aciertos de los diez mensajes de prueba saca gpt-6-luna con una
buena instrucción: es el punto de partida contra el que se compara el adaptado.

    uv run python comparar.py

Hace una llamada por mensaje y gasta saldo; copia .env.example como .env y pon
tu clave. Diez mensajes cortos salen por unos céntimos. El flujo de GitHub no
llama a la API: las pruebas ejecutan este script con un cliente falso.
"""

import json
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

AQUI = Path(__file__).resolve().parent
MODELO = "gpt-6-luna"

INSTRUCCION = """Clasifica mensajes de clientes de Brújula,
una tienda de material de montaña.
Responde solo con una categoría, en minúsculas y sin tildes:
devolucion: cambiar de talla o devolver un artículo, o un artículo equivocado.
envio: plazos, seguimiento, dirección, anulación del envío o paquete incompleto.
garantia: un producto roto, que falla o que no funciona.
producto: dudas sobre un artículo antes de comprarlo y precios para grupos.
cobro: cargos, facturas, importes cobrados y dinero de pedidos anulados."""


def medir(cliente, filas):
    """Devuelve las respuestas dichas y los aciertos de la lista."""
    dichas = []
    for fila in filas:
        mensaje = fila["prompt"][1]["content"]
        respuesta = cliente.responses.create(
            model=MODELO, instructions=INSTRUCCION, input=mensaje,
            reasoning={"effort": "none"},
        )
        dichas.append(respuesta.output_text.strip())
    return dichas


def main():
    load_dotenv()
    cliente = OpenAI()
    conjunto = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
    with open(conjunto / "prueba.jsonl", encoding="utf-8") as fichero:
        prueba = [json.loads(linea) for linea in fichero]

    dichas = medir(cliente, prueba)
    aciertos = 0
    for fila, dicha in zip(prueba, dichas):
        esperada = fila["completion"][0]["content"]
        aciertos += dicha == esperada
        print(f"{fila['id']}  esperada: {esperada:<10}  luna: {dicha}")

    print(f"{MODELO} con la instrucción: {aciertos}/{len(prueba)}")


if __name__ == "__main__":
    main()
