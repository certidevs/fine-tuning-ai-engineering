"""Esqueleto del núcleo de un servicio de modelo ajustado.

Es la parte del servicio que se puede probar sin modelo: el contrato de la
entrada, la comprobación de lo que dice la salida, la cabecera de versión, la
respuesta de salud y la cifra que apaga el adaptador. El modelo entra como una
función que recibe el texto y devuelve lo que dice.

    from plantilla_servicio import clasificar, salud

    def decir(texto):
        return modelo_local(texto)

    clasificar(decir, "Me han cobrado dos veces.", version="ajuste-v1")

Las rutas HTTP se montan encima, con FastAPI u otro; aquí no hay ninguna.

    uv run python 06-despliegue/plantillas/plantilla_servicio.py
"""

from __future__ import annotations

CATEGORIAS = ("devolucion", "envio", "garantia", "producto", "cobro")
CABECERA_VERSION = "X-Version-Modelo"


class EntradaInvalida(ValueError):
    """La petición no cumple el contrato."""


class RespuestaFuera(RuntimeError):
    """El modelo dijo algo que no está en la lista de categorías."""

    def __init__(self, dicho):
        super().__init__(f"Respuesta fuera de la lista: {dicho[:40]!r}")
        self.dicho = dicho


def validar(texto: str, maximo: int = 2000) -> str:
    """Comprueba el contrato de la entrada y devuelve el texto sin espacios."""
    valor = texto.strip()
    if not valor:
        raise EntradaInvalida("texto vacío")
    if len(valor) > maximo:
        raise EntradaInvalida(f"demasiado largo: {len(valor)} de {maximo} caracteres")
    return valor


def clasificar(decir, texto: str, version: str, categorias=CATEGORIAS,
               maximo: int = 2000) -> dict:
    """Valida, pregunta al modelo y comprueba lo que dice.

    `decir` es tu modelo: una función que recibe el texto y devuelve lo que
    contesta. Si dice algo que no está en `categorias`, no se improvisa nada:
    revienta con `RespuestaFuera` y quien monta el servicio lo contesta con 502.
    """
    if not version:
        raise EntradaInvalida("sin versión: la respuesta no se podría rastrear")
    mensaje = validar(texto, maximo)
    dicho = decir(mensaje).strip()
    if dicho not in categorias:
        raise RespuestaFuera(dicho)
    return {"categoria": dicho, "version": version}


def salud(version: str) -> dict:
    """Lo que contesta la ruta de salud."""
    return {"estado": "ok", "version": version}


def cabeceras(version: str) -> dict:
    """Las cabeceras que lleva toda respuesta."""
    return {CABECERA_VERSION: version}


def apagar(aciertos: int, total: int, minimo: float) -> bool:
    """Si la muestra semanal cae por debajo de la cifra de apagado."""
    if total < 1:
        raise EntradaInvalida("sin mensajes: la proporción no se puede calcular")
    if not 0 < minimo <= 1:
        raise EntradaInvalida(f"el mínimo tiene que estar entre 0 y 1, va {minimo}")
    return aciertos / total < minimo


DEMO = ["Me han cobrado dos veces el mismo pedido.",
        "La mochila llegó con la cremallera rota.",
        "¿Cuándo sale mi pedido?"]


def decir_demo(texto: str) -> str:
    """Un modelo de mentira para la demo y para las pruebas."""
    if "cobrado" in texto:
        return "cobro"
    if "rota" in texto:
        return " garantia "
    return "envio"


if __name__ == "__main__":
    version = "ajuste-v1"
    print(salud(version), cabeceras(version))
    for texto in DEMO:
        print(f"{texto[:38]:<40}{clasificar(decir_demo, texto, version)}")
    print("Apagado con 7 de 20 y mínimo 0,8:", apagar(7, 20, 0.8))
    for mala in ("", "x" * 2001):
        try:
            validar(mala)
        except EntradaInvalida as error:
            print(f"Entrada rechazada: {error}")
    try:
        clasificar(lambda texto: "poema", "Escríbeme un poema.", version)
    except RespuestaFuera as error:
        print(f"Salida rechazada: {error}")