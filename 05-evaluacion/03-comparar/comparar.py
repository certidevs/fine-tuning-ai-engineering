"""Código de la lección "Comparar con el modelo de partida y con un buen prompt": cuatro alternativas, la misma prueba.

Compara el modelo de partida, el mismo con cinco ejemplos en el prompt, el
ajustado y gpt-6-luna con instrucción, sobre los diez mensajes de prueba.
Repite cada pasada tres veces y se queda con la mediana. Guarda el resultado en
`comparacion.json`, con las respuestas, los fallos, las huellas de los
ficheros y la memoria de cada modelo.

    uv run python comparar.py medir          # mide (pesado y con API)
    uv run python comparar.py tabla          # la tabla de aciertos
    uv run python comparar.py errores        # los mensajes que fallan
    uv run python comparar.py prompt         # cómo va el prompt con ejemplos
    uv run python comparar.py instruccion    # prompt corto frente a largo (pesado)

`tabla`, `errores` y `prompt` leen el `comparacion.json` que viene con el
repositorio, así que el flujo de GitHub los ejecuta. `medir` y `instruccion`
descargan Qwen/Qwen3.5-0.8B y `medir` además llama a la API: no se ejecutan en
el flujo.
"""

import hashlib
import json
import statistics
import sys
import textwrap
import time
from pathlib import Path

from dotenv import load_dotenv

CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
MODELO = "Qwen/Qwen3.5-0.8B"
REMOTO = "gpt-6-luna"
AQUI = Path(__file__).resolve().parent
# El conjunto lo preparó la lección 04 del módulo 02 y el adaptador lo guarda
# la lección 04 del módulo 03.
CONJUNTO = AQUI.parents[1] / "02-datos" / "04-preparar-conjunto"
ADAPTADOR = AQUI.parents[1] / "03-lora" / "04-primer-ajuste" / "salida" / "ajuste-v1"
SALIDA = AQUI / "comparacion.json"
INSTRUCCION = (
    "Clasifica el mensaje de cliente de Brújula, una tienda de montaña. "
    "Categorías: devolucion para devolver o reembolsar. Envio para entrega, "
    "seguimiento o retraso. Garantia para averías o cobertura. Producto para "
    "características, talla o disponibilidad. Cobro para pagos o facturas. "
    "Devuelve solo una categoría, en minúsculas, sin explicación. Si hay varias, "
    "elige el motivo principal."
)


def leer(nombre):
    with open(CONJUNTO / f"{nombre}.jsonl", encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero if linea.strip()]


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def etiqueta(texto):
    valor = " ".join(texto.lower().split()).strip(" .,:;!¿?\n\t")
    return valor if valor in CATEGORIAS else "ninguna"


def ejemplos_por_categoria():
    ejemplos = {}
    for fila in leer("entrenamiento"):
        ejemplos.setdefault(fila["completion"][-1]["content"], fila)
    return [ejemplos[categoria] for categoria in sorted(CATEGORIAS)]


def con_ejemplos(fila, ejemplos, instruccion=None):
    turnos = [fila["prompt"][0]]
    if instruccion:
        turnos = [{"role": "system", "content": instruccion}]
    for ejemplo in ejemplos:
        turnos += [ejemplo["prompt"][-1], ejemplo["completion"][-1]]
    return turnos + [fila["prompt"][-1]]


def cargar_modelo():
    import torch
    from huggingface_hub.utils import disable_progress_bars
    from huggingface_hub.utils import logging as avisos_hub
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from transformers.utils import logging

    avisos_hub.set_verbosity_error()
    logging.set_verbosity_error()
    logging.disable_progress_bar()
    disable_progress_bars()
    torch.set_num_threads(2)
    tokenizador = AutoTokenizer.from_pretrained(MODELO)
    modelo = AutoModelForCausalLM.from_pretrained(MODELO, dtype=torch.float32)
    return modelo.eval(), tokenizador


def responder(modelo, tokenizador, mensajes):
    entrada = tokenizador.apply_chat_template(
        mensajes, add_generation_prompt=True, enable_thinking=False,
        return_dict=True, return_tensors="pt")
    salida = modelo.generate(**entrada, max_new_tokens=12, do_sample=False)
    nuevos = salida[0, entrada["input_ids"].shape[1]:]
    return etiqueta(tokenizador.decode(nuevos, skip_special_tokens=True))


def pasada_remota(cliente, prueba):
    predicciones, entrada, salida = [], 0, 0
    for fila in prueba:
        respuesta = cliente.responses.create(
            model=REMOTO, instructions=INSTRUCCION,
            input=fila["prompt"][-1]["content"],
            reasoning={"effort": "none"}, max_output_tokens=64)
        if respuesta.status != "completed":
            raise RuntimeError(f"Respuesta incompleta: {respuesta.incomplete_details}")
        predicciones.append(etiqueta(respuesta.output_text))
        entrada += respuesta.usage.input_tokens
        salida += respuesta.usage.output_tokens
    centimos = (entrada * 0.10 + salida * 0.50) / 1_000_000 * 100
    return {"predicciones": predicciones, "tokens_entrada": entrada,
            "tokens_salida": salida, "coste_centimos": centimos}


def tres_pasadas(una_pasada, reales):
    """Repite la pasada tres veces y devuelve la más cercana a la mediana."""
    pasadas = []
    for _ in range(3):
        inicio = time.perf_counter()
        pasada = una_pasada()
        pasada["segundos"] = time.perf_counter() - inicio
        pasada["aciertos"] = sum(
            real == dicha for real, dicha in zip(reales, pasada["predicciones"]))
        pasadas.append(pasada)
    medianas = {
        campo: statistics.median(pasada[campo] for pasada in pasadas)
        for campo in pasadas[0] if campo != "predicciones"
    }
    medianas["aciertos"] = int(medianas["aciertos"])
    cercana = min(pasadas, key=lambda p: abs(p["aciertos"] - medianas["aciertos"]))
    return {**cercana, **medianas}


def pasada_local(modelo, tokenizador, peticiones):
    return lambda: {"predicciones": [
        responder(modelo, tokenizador, mensajes) for mensajes in peticiones]}


def medir():
    from huggingface_hub import try_to_load_from_cache
    from openai import OpenAI
    from peft import PeftModel

    load_dotenv()
    prueba, ejemplos = leer("prueba"), ejemplos_por_categoria()
    reales = [fila["completion"][-1]["content"] for fila in prueba]
    solos = [fila["prompt"] for fila in prueba]
    cinco = [con_ejemplos(fila, ejemplos) for fila in prueba]
    modelo, tokenizador = cargar_modelo()
    revision = Path(try_to_load_from_cache(MODELO, "config.json")).parent.name

    resultados = {
        "base": tres_pasadas(pasada_local(modelo, tokenizador, solos), reales),
        "con_ejemplos": tres_pasadas(pasada_local(modelo, tokenizador, cinco), reales),
    }
    memoria_base = round(modelo.get_memory_footprint() / 1024**2, 1)
    modelo = PeftModel.from_pretrained(modelo, str(ADAPTADOR)).eval()
    resultados["ajustado"] = tres_pasadas(
        pasada_local(modelo, tokenizador, solos), reales)
    memoria_ajustado = round(modelo.get_memory_footprint() / 1024**2, 1)
    cliente = OpenAI()
    resultados[REMOTO] = tres_pasadas(lambda: pasada_remota(cliente, prueba), reales)

    config = json.loads((ADAPTADOR / "adapter_config.json").read_text())
    huella = {
        "modelo": MODELO,
        "revision": revision,
        "adaptador_sha256": sha256(ADAPTADOR / "adapter_model.safetensors"),
        "rango_lora": config["r"],
        "entrenamiento_sha256": sha256(CONJUNTO / "entrenamiento.jsonl"),
        "prueba_sha256": sha256(CONJUNTO / "prueba.jsonl"),
        "codigo_sha256": sha256(__file__),
        "ids_ejemplos": [fila["id"] for fila in ejemplos],
        "ids_prueba": [fila["id"] for fila in prueba],
        "memoria_mib": {"base": memoria_base, "con_ejemplos": memoria_base,
                        "ajustado": memoria_ajustado, REMOTO: None},
    }
    casos = [{"id": f["id"], "real": real} for f, real in zip(prueba, reales)]
    fallos = {
        nombre: [{**caso, "predicha": dicha}
                 for caso, dicha in zip(casos, resultado["predicciones"])
                 if dicha != caso["real"]]
        for nombre, resultado in resultados.items()
    }
    datos = {"resultados": resultados, "fallos": fallos,
             "huella": huella, "casos": casos}
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    tabla()


def abrir():
    if not SALIDA.exists():
        sys.exit(f"Falta {SALIDA.name}: ejecuta antes comparar.py medir")
    return json.loads(SALIDA.read_text(encoding="utf-8"))


def tabla():
    datos = abrir()
    total = len(datos["casos"])
    print(f"{'alternativa':<14}{'aciertos':>9}{f's/{total}':>8}{'céntimos':>10}{'MiB':>8}")
    for nombre, r in datos["resultados"].items():
        memoria = datos["huella"]["memoria_mib"][nombre]
        mib = f"{memoria:.0f}" if memoria else "remoto"
        aciertos = f"{r['aciertos']}/{total}"
        print(f"{nombre:<14}{aciertos:>9}{r['segundos']:>8.1f}"
              f"{r.get('coste_centimos', 0):>10.3f}{mib:>8}")
    remoto = datos["resultados"][REMOTO]
    millon = remoto["coste_centimos"] / total * 1_000_000 / 100
    print(f"\n{REMOTO}: {remoto['tokens_entrada']} tokens de entrada y "
          f"{remoto['tokens_salida']} de salida cada {total} mensajes")
    print(f"Un millón de mensajes costaría unos {millon:.0f} dólares")


def errores():
    datos = abrir()
    filas = {fila["id"]: fila for fila in leer("prueba")}
    resultados = datos["resultados"]
    print(f"{'msj':<5}{'real':<12}" + "".join(f"{n:<14}" for n in resultados))
    fallados = []
    for posicion, caso in enumerate(datos["casos"]):
        dichas = [r["predicciones"][posicion] for r in resultados.values()]
        if any(dicha != caso["real"] for dicha in dichas):
            fila = filas[caso["id"]]
            fallados.append(fila)
            print(f"{fila['origen_id']:<5}{caso['real']:<12}"
                  + "".join(f"{dicha:<14}" for dicha in dichas))
    print()
    for fila in fallados:
        texto = f"{fila['origen_id']}: {fila['prompt'][-1]['content']}"
        print(textwrap.fill(texto, width=70, subsequent_indent="    "))


def prompt():
    fila = leer("prueba")[1]
    for turno in con_ejemplos(fila, ejemplos_por_categoria()):
        print(textwrap.fill(turno["content"], width=88, subsequent_indent=" " * 11,
                            initial_indent=f"{turno['role']:<11}"))


def instruccion():
    cortas = abrir()["resultados"]["con_ejemplos"]["predicciones"]
    prueba, ejemplos = leer("prueba"), ejemplos_por_categoria()
    modelo, tokenizador = cargar_modelo()
    largas = [
        responder(modelo, tokenizador, con_ejemplos(fila, ejemplos, INSTRUCCION))
        for fila in prueba
    ]
    reales = [fila["completion"][-1]["content"] for fila in prueba]
    print(f"{'msj':<5}{'real':<12}{'corta':<12}larga")
    for fila, real, corta, larga in zip(prueba, reales, cortas, largas):
        print(f"{fila['origen_id']:<5}{real:<12}{corta:<12}{larga}")
    for nombre, dichas in [("corta", cortas), ("larga", largas)]:
        aciertos = sum(real == dicha for real, dicha in zip(reales, dichas))
        print(f"instrucción {nombre}: {aciertos}/{len(prueba)}")


VISTAS = {"medir": medir, "tabla": tabla, "errores": errores,
          "prompt": prompt, "instruccion": instruccion}

if __name__ == "__main__":
    vista = sys.argv[1] if len(sys.argv) > 1 else "tabla"
    if vista not in VISTAS:
        sys.exit(f"Elige una de estas órdenes: {', '.join(VISTAS)}")
    VISTAS[vista]()
