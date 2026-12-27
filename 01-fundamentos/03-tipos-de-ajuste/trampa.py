"""Código de la lección "Ajuste supervisado, por refuerzo y destilación".

Pruebas tramposas sobre la función de recompensa estricta y una versión laxa
basada en subcadenas.
"""

from puntuar import puntuar, puntuar_laxa

casos = [
    ("no es envio, es devolucion", "envio"),
    ("devolucion envio garantia producto cobro", "envio"),
    ("envio, quizá", "envio"),
]
for salida, esperada in casos:
    print(
        f"{salida!r:<42} estricta={puntuar(salida, esperada)}"
        f"  laxa={puntuar_laxa(salida, esperada)}"
    )