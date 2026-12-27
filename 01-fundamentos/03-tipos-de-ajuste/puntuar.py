"""Código de la lección "Ajuste supervisado, por refuerzo y destilación".

Funciones de recompensa para clasificar mensajes: una estricta y una laxa que
el modelo puede explotar.
"""


def puntuar(salida: str, categoria_correcta: str) -> int:
    return int(salida.strip().lower() == categoria_correcta)


def puntuar_laxa(salida: str, categoria_correcta: str) -> int:
    return int(categoria_correcta in salida.lower())


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["casos"]:
        for salida in ("envio\n", "ENVIO", "envío"):
            print(f"{salida!r} -> {puntuar(salida, 'envio')}")
    else:
        print("Respuesta exacta:", puntuar("envio", "envio"))
        print("Etiqueta con explicación:", puntuar("envio, quizá", "envio"))