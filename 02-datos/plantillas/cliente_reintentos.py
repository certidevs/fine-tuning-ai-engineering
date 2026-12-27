"""Cliente con reintentos y registro: pieza lista para llevar.

Envuelve una función que llama a un modelo (por ejemplo,
`cliente.responses.create`) con reintentos limitados, espera creciente entre
intentos y registro de cada uno. Nunca imprime ni guarda claves. El curso no
lo da; llévalo a tu proyecto y pásale la función de llamada de tu cliente.

    uv run python 02-datos/plantillas/cliente_reintentos.py
"""

import logging
import time

registro = logging.getLogger("cliente")


def llamar_con_reintentos(llamada, *, intentos: int = 3,
                          espera_inicial: float = 0.5,
                          espera_maxima: float = 8.0,
                          dormir=time.sleep,
                          registro=registro):
    """Llama a `llamada` reintentando cuando falla; devuelve su valor.

    - `intentos`: número total de intentos, incluido el primero.
    - `espera_inicial` y `espera_maxima`: la espera duplica en cada fallo y
      nunca pasa de `espera_maxima` segundos.
    - `dormir`: función que espera; en las pruebas se pasa una que no duerme.
    - `registro`: donde se anotan los fallos; nunca lleva la clave.

    Si todos los intentos fallan, relanza el último error.
    """
    for intento in range(1, intentos + 1):
        try:
            return llamada()
        except Exception as error:
            if intento == intentos:
                registro.error("Intento %d de %d falló: %s",
                               intento, intentos, error)
                raise
            espera = min(espera_inicial * 2 ** (intento - 1), espera_maxima)
            registro.warning("Intento %d de %d falló: %s. Reintento en %.1f s",
                             intento, intentos, error, espera)
            dormir(espera)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    intentos_realizados = []
    esperas = []

    def llamada_inestable():
        intentos_realizados.append(1)
        if len(intentos_realizados) < 3:
            raise TimeoutError("El modelo no respondió a tiempo")
        return "categoría correcta"

    resultado = llamar_con_reintentos(llamada_inestable, dormir=esperas.append)
    print("Resultado:", resultado)
    print("Intentos necesarios:", len(intentos_realizados))
    print("Esperas entre intentos:", esperas)