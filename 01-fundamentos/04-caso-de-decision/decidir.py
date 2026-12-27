"""Código de la lección "Analizar tres casos y decidir".

Calcula el coste anual de cada escenario, el ahorro bruto y una decisión
explícita según cinco filtros. Modos:

    uv run python decidir.py casos         # los tres escenarios de Brújula
    uv run python decidir.py sensibilidad   # cambia un supuesto y mira
    uv run python decidir.py umbral        # volumen que cubre el servicio
    uv run python decidir.py local         # Qwen3.5-0.8B en local (pesado)

El modo local descarga el modelo (varios GB) y ejecuta en CPU: es gratis, pero
tarda. El flujo de GitHub no lo ejecuta; solo comprueba que compila.
"""

import csv
import json
import logging
import statistics
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DATOS = Path(__file__).resolve().parents[2] / "datos"

with open(AQUI / "tarifas.json", encoding="utf-8") as fichero:
    tarifa = json.load(fichero)["modelo"]
precio_entrada = tarifa["entrada_usd_por_millon"]
precio_salida = tarifa["salida_usd_por_millon"]


def coste(entrada, salida):
    return (
        entrada * precio_entrada / 1_000_000
        + salida * precio_salida / 1_000_000
    )


def numero_es(valor, decimales=2):
    return f"{valor:,.{decimales}f}".translate(str.maketrans(".,", ",."))


def evaluar(caso):
    por_peticion = coste(caso["tokens_entrada"], caso["tokens_salida"])
    coste_corto = coste(caso["tokens_prompt_corto"], caso["tokens_salida"])
    anual = por_peticion * caso["peticiones_dia"] * 365
    ahorro_bruto = (por_peticion - coste_corto) * caso["peticiones_dia"] * 365
    if caso["datos_cambian"]:
        decision = "NO ajustar: recuperar la política vigente y derivar dudas"
    elif not caso["tarea_estable"]:
        decision = "NO ajustar: la tarea aún cambia"
    elif caso["ejemplos_revisados"] < caso["minimo_ejemplos"]:
        decision = "NO ajustar todavía: reunir y revisar más ejemplos"
    elif caso["prompt_satisface_umbral"]:
        decision = "NO ajustar: la instrucción ya supera el umbral"
    elif ahorro_bruto <= caso["coste_anual_servicio"]:
        decision = "NO ajustar: el ahorro bruto no cubre el servicio estimado"
    else:
        decision = "SÍ a un experimento supervisado, NO a desplegar sin prueba"
    return por_peticion, anual, ahorro_bruto, decision


casos = [
    {
        "nombre": "Devoluciones: norma cambiante",
        "peticiones_dia": 40,
        "tokens_entrada": 800,
        "tokens_salida": 100,
        "tokens_prompt_corto": 100,
        "datos_cambian": True,
        "tarea_estable": False,
        "ejemplos_revisados": 40,
        "minimo_ejemplos": 400,
        "prompt_satisface_umbral": False,
        "coste_anual_servicio": 0,
        "riesgo": "Prometer una devolución que la política excluye",
    },
    {
        "nombre": "Clasificación: formato estricto",
        "peticiones_dia": 250,
        "tokens_entrada": 1_000,
        "tokens_salida": 10,
        "tokens_prompt_corto": 100,
        "datos_cambian": False,
        "tarea_estable": True,
        "ejemplos_revisados": 40,
        "minimo_ejemplos": 400,
        "prompt_satisface_umbral": False,
        "coste_anual_servicio": 0,
        "riesgo": "Enviar un mensaje a la cola equivocada",
    },
    {
        "nombre": "Clasificación: gran volumen estable",
        "peticiones_dia": 50_000,
        "tokens_entrada": 1_500,
        "tokens_salida": 10,
        "tokens_prompt_corto": 100,
        "datos_cambian": False,
        "tarea_estable": True,
        "ejemplos_revisados": 400,
        "minimo_ejemplos": 400,
        "prompt_satisface_umbral": False,
        "coste_anual_servicio": 500,
        "riesgo": "Ocultar un cobro o una garantía urgente",
    },
]


def mostrar_casos():
    print(
        f"Tarifa: {tarifa['id']} | entrada {numero_es(precio_entrada, 1)} USD/M"
        f" | salida {numero_es(precio_salida, 1)} USD/M"
    )
    for caso in casos:
        por_peticion, anual, ahorro, decision = evaluar(caso)
        print(f"\n{caso['nombre']}")
        print(
            f"  {numero_es(caso['peticiones_dia'], 0)}/día"
            f" | {numero_es(por_peticion, 8)} USD/petición"
            f" ({numero_es(por_peticion * 100, 5)} cént.)"
            f" | {numero_es(anual)} USD/año"
        )
        print(f"  Ejemplos: {caso['ejemplos_revisados']} | riesgo: {caso['riesgo']}")
        print(f"  Ahorro bruto con prompt corto: {numero_es(ahorro)} USD/año")
        print(f"  Decisión: {decision}")


def mostrar_sensibilidad():
    base = casos[2]
    variantes = [
        ("5.000/día, servicio 500 USD", {**base, "peticiones_dia": 5_000}),
        ("50.000/día, servicio 500 USD", base),
        ("50.000/día, servicio 3.000 USD", {**base, "coste_anual_servicio": 3_000}),
        ("50.000/día, prompt ya cumple", {**base, "prompt_satisface_umbral": True}),
    ]
    print("Sensibilidad sobre el caso de clasificación estable:")
    for etiqueta, variante in variantes:
        _, _, ahorro, decision = evaluar(variante)
        print(
            f"  {etiqueta:<31} ahorro={numero_es(ahorro):>9} USD"
            f"  -> {decision}"
        )


def mostrar_umbral():
    base = casos[2]
    for volumen, servicio in ((12_000, 700), (25_000, 700)):
        caso = {
            **base,
            "peticiones_dia": volumen,
            "coste_anual_servicio": servicio,
        }
        _, _, ahorro, decision = evaluar(caso)
        saldo = ahorro - caso["coste_anual_servicio"]
        print(
            f"{numero_es(volumen, 0)}/día"
            f" | ahorro bruto={numero_es(ahorro)} USD"
            f" | servicio={numero_es(caso['coste_anual_servicio'])} USD"
            f" | saldo={numero_es(saldo)} USD"
        )
        print(f"  Decisión: {decision}")


def probar_local():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from transformers.utils import logging as tlog

    tlog.disable_progress_bar()
    tlog.set_verbosity_error()
    logging.getLogger("transformers").setLevel(logging.ERROR)
    torch.set_num_threads(4)

    modelo_id = "Qwen/Qwen3.5-0.8B"
    tokenizador = AutoTokenizer.from_pretrained(modelo_id)
    modelo = AutoModelForCausalLM.from_pretrained(
        modelo_id, dtype=torch.float32
    ).to("cpu")
    modelo.eval()
    with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
        mensajes = list(csv.DictReader(fichero))
    politica = (DATOS / "politicas" / "devoluciones.md").read_text(encoding="utf-8")
    consulta = mensajes[24]["texto"]
    sistema = (
        "Responde como atención al cliente de Brújula. Usa solo la política "
        "incluida. Si no basta para decidir, dilo y no inventes excepciones.\n\n"
        f"POLÍTICA VIGENTE:\n{politica}"
    )
    entrada = tokenizador.apply_chat_template(
        [{"role": "system", "content": sistema}, {"role": "user", "content": consulta}],
        tokenize=True, add_generation_prompt=True, enable_thinking=False,
        return_dict=True, return_tensors="pt",
    )
    duraciones = []
    salida = None
    for _ in range(3):
        inicio = time.perf_counter()
        with torch.inference_mode():
            salida = modelo.generate(
                **entrada, max_new_tokens=100, do_sample=False,
                eos_token_id=tokenizador.eos_token_id,
            )
        duraciones.append(time.perf_counter() - inicio)
    segundos = statistics.median(duraciones)
    assert salida is not None
    respuesta = tokenizador.decode(
        salida[0, entrada["input_ids"].shape[1]:], skip_special_tokens=True
    ).strip()
    print(
        f"Qwen local | {entrada['input_ids'].shape[1]} tokens"
        f" | mediana de 3 inferencias: {numero_es(segundos, 1)} s"
    )
    print(f"Mensaje real: {consulta}")
    print(f"Salida real: {respuesta}")


if len(sys.argv) < 2:
    sys.exit("Uso: python decidir.py casos|sensibilidad|umbral|local")
modo = sys.argv[1]
if modo == "casos":
    mostrar_casos()
elif modo == "sensibilidad":
    mostrar_sensibilidad()
elif modo == "umbral":
    mostrar_umbral()
elif modo == "local":
    probar_local()