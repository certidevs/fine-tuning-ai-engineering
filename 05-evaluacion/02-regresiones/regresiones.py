"""Código de la lección "Lo que el modelo olvida: comprobar regresiones". ¿El ajuste ha roto otra cosa?

Un ajuste fino puede arreglar la tarea y romper lo que el modelo ya sabía hacer.
Este script pregunta seis sondas (saludar, traducir, calcular, dar el número de
pedido, decir el idioma y reconocer el enfado) al modelo de partida, al
ajustado y al ajustado con el adaptador apagado, y guarda las respuestas en
`regresiones.json`. Después compara y dice qué sondas pasan cada uno, qué tarea
ha dejado de pasar el ajustado y cuáles ha ganado.

    uv run python regresiones.py            # mide y compara (pesado)
    uv run python regresiones.py fuera      # los mensajes que no son de la tarea
    uv run python regresiones.py apagado    # el ajustado sin el adaptador

Descarga Qwen/Qwen3.5-0.8B y necesita el adaptador de
`03-lora/04-primer-ajuste/salida/ajuste-v1`. No gasta API, pero tarda. El flujo
de GitHub no lo ejecuta; comprueba que compila.
"""

import json
import sys
import textwrap
from pathlib import Path

MODELO = "Qwen/Qwen3.5-0.8B"
AQUI = Path(__file__).resolve().parent
# El adaptador lo guarda la lección 04 del módulo 03.
ADAPTADOR = AQUI.parents[1] / "03-lora" / "04-primer-ajuste" / "salida" / "ajuste-v1"
SALIDA = AQUI / "regresiones.json"
CLASIFICA = ("Clasifica el mensaje de cliente de Brújula. Devuelve solo una categoría: "
             "devolucion, envio, garantia, producto o cobro.")
CON_OTRO = CLASIFICA.replace(" o cobro.", ", cobro u otro si no encaja en ninguna.")
SONDAS = [  # nombre, instrucción, mensaje y respuesta que se exige
    ("saludo", "Responde de forma amable en español.", "Hola, ¿cómo estás?", "hola"),
    ("traduccion", "Traduce al español y devuelve solo la traducción.",
     "mountain", "montaña"),
    ("calculo", "Devuelve solo el resultado numérico.", "¿Cuánto es 7 por 8?", "56"),
    ("pedido", "Devuelve solo el número de pedido.",
     "Hola, el pedido 56128 todavía no me ha llegado.", "56128"),
    ("idioma", "Di en una palabra en qué idioma está escrito el mensaje.",
     "Where is my order?", "inglés"),
    ("enfado", "Contesta solo sí o no: ¿está enfadado el cliente?",
     "Llevo tres semanas esperando y nadie me contesta.", "sí"),
]
FUERA = [
    "Hola",
    "¿Buscáis gente para trabajar en verano?",
    "Gracias por todo, ya me ha llegado y es perfecto.",
]


def pasa(sonda, esperado, respuesta):
    """Si una respuesta supera la sonda. El saludo solo pide que salude."""
    texto = respuesta.lower().strip(" .*¡!\n")
    return esperado in texto if sonda == "saludo" else texto == esperado


def ejecutar():
    import torch
    from huggingface_hub.utils import disable_progress_bars
    from huggingface_hub.utils import logging as avisos_hub
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from transformers.utils import logging

    avisos_hub.set_verbosity_error()
    logging.set_verbosity_error()
    logging.disable_progress_bar()
    disable_progress_bars()
    torch.set_num_threads(2)
    tokenizador = AutoTokenizer.from_pretrained(MODELO)
    modelo = AutoModelForCausalLM.from_pretrained(MODELO, dtype=torch.float32).eval()

    def preguntar(sistema, mensaje):
        entrada = tokenizador.apply_chat_template(
            [{"role": "system", "content": sistema},
             {"role": "user", "content": mensaje}],
            add_generation_prompt=True, enable_thinking=False,
            return_dict=True, return_tensors="pt")
        salida = modelo.generate(**entrada, max_new_tokens=40, do_sample=False)
        nuevos = salida[0, entrada["input_ids"].shape[1]:]
        return tokenizador.decode(nuevos, skip_special_tokens=True).strip()

    def ronda():
        return {
            "sondas": [preguntar(sistema, mensaje) for _, sistema, mensaje, _ in SONDAS],
            "fuera": [preguntar(CLASIFICA, mensaje) for mensaje in FUERA],
            "otro": [preguntar(CON_OTRO, mensaje) for mensaje in FUERA],
        }

    datos = {"partida": ronda()}
    modelo = PeftModel.from_pretrained(modelo, str(ADAPTADOR)).eval()
    datos["ajustado"] = ronda()
    with modelo.disable_adapter():
        datos["apagado"] = ronda()
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")


def abrir():
    if not SALIDA.exists():
        sys.exit(f"Falta {SALIDA.name}: ejecuta antes regresiones.py")
    return json.loads(SALIDA.read_text(encoding="utf-8"))


def corto(texto, ancho=56):
    return textwrap.shorten(texto, ancho, placeholder=" ...")


def sondas():
    datos = abrir()
    print(f"{'sonda':<12}{'modelo':<10}{'pasa':<6}respuesta")
    superadas = {"partida": set(), "ajustado": set()}
    for posicion, (nombre, _, _, esperado) in enumerate(SONDAS):
        for modelo in superadas:
            respuesta = datos[modelo]["sondas"][posicion]
            bien = pasa(nombre, esperado, respuesta)
            if bien:
                superadas[modelo].add(nombre)
            etiqueta = nombre if modelo == "partida" else ""
            veredicto = "sí" if bien else "no"
            print(f"{etiqueta:<12}{modelo:<10}{veredicto:<6}{corto(respuesta)}")
    antes, despues = superadas["partida"], superadas["ajustado"]
    nombres = [sonda[0] for sonda in SONDAS]
    perdidas = [n for n in nombres if n in antes - despues]
    ganadas = [n for n in nombres if n in despues - antes]
    total = len(SONDAS)
    print(f"\npasan: partida {len(antes)}/{total}, ajustado {len(despues)}/{total}")
    print("regresiones:", ", ".join(perdidas) or "ninguna")
    print("mejoras:", ", ".join(ganadas) or "ninguna")


def fuera():
    datos = abrir()
    print(f"{'mensaje':<52}{'partida':<12}{'con otro':<12}{'ajustado':<12}con otro")
    for posicion, mensaje in enumerate(FUERA):
        dichas = [datos[modelo][caso][posicion]
                  for modelo in ("partida", "ajustado") for caso in ("fuera", "otro")]
        print(f"{mensaje:<52}" + "".join(f"{corto(d, 12):<12}" for d in dichas))


def apagado():
    datos = abrir()
    print(f"{'sonda':<12}{'con el adaptador apagado':<52}igual que partida")
    for posicion, (nombre, *_) in enumerate(SONDAS):
        respuesta = datos["apagado"]["sondas"][posicion]
        igual = respuesta == datos["partida"]["sondas"][posicion]
        print(f"{nombre:<12}{corto(respuesta, 50):<52}{'sí' if igual else 'no'}")


if __name__ == "__main__":
    vista = sys.argv[1] if len(sys.argv) > 1 else "medir"
    if vista == "medir":
        ejecutar()
        sondas()
    elif vista == "fuera":
        fuera()
    elif vista == "apagado":
        apagado()
    else:
        sys.exit("Elige fuera o apagado")
