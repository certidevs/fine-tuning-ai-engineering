"""Código de la lección "Reentrenar: cuándo y con qué datos". Arreglar con la instrucción o reentrenar.

Añade los mensajes de bicicletas a la instrucción del sistema y mira si el
adaptador pasa de fallar a acertar sin reentrenar. Después compara con
gpt-6-luna con la instrucción larga, que es la opción de reserva.

    uv run python instruccion.py

Descarga Qwen/Qwen3.5-0.8B y llama a la API con los treinta mensajes de las
bicicletas: no reentrena, pero gasta unos céntimos. Copia .env.example como .env
y pon tu clave. El flujo de GitHub no lo ejecuta.
"""

from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from modelo import AQUI, SISTEMA, cargar, fallos, leer_csv

FRASE = (
    " La tienda también vende bicicletas. Cambiar la talla o el color es devolucion, "
    "algo roto o que falla es garantia y un precio para un grupo es producto.")
INSTRUCCION = """Clasifica mensajes de clientes de Brújula,
una tienda de material de montaña.
Responde solo con una categoría, en minúsculas y sin tildes:
devolucion: cambiar de talla o devolver un artículo, o un artículo equivocado.
envio: plazos, seguimiento, dirección, anulación del envío o paquete incompleto.
garantia: un producto roto, que falla o que no funciona.
producto: dudas sobre un artículo antes de comprarlo y precios para grupos.
cobro: cargos, facturas, importes cobrados y dinero de pedidos anulados."""

load_dotenv()
cliente = OpenAI()
bicis = leer_csv(AQUI / "bicis.csv")
con_frase = [
    {**f, "prompt": [{"role": "system", "content": SISTEMA + FRASE}, f["prompt"][1]]}
    for f in bicis]
modelo = cargar()
for nombre, filas in (("ajuste-v1", bicis), ("ajuste-v1 con la frase", con_frase)):
    print(f"{nombre + ':':<32}{len(filas) - len(fallos(modelo, filas))}/{len(filas)}")

bien = 0
for fila in bicis:
    respuesta = cliente.responses.create(
        model="gpt-6-luna", instructions=INSTRUCCION,
        input=fila["prompt"][1]["content"], reasoning={"effort": "none"})
    bien += respuesta.output_text.strip() == fila["completion"][0]["content"]
print(f"\n{'gpt-6-luna con la instrucción:':<32}{bien}/{len(bicis)}")
