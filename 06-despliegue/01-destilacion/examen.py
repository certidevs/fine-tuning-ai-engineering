"""Código de la lección "Destilar un modelo grande en uno pequeño": el examen del profesor.

Pregunta los mensajes de prueba y de validación al modelo grande con instrucción
y lista los fallos. Es la nota con la que se compara después lo que aprende el
modelo pequeño del profesor.

    uv run python examen.py

Llama a la API con los cincuenta y cinco mensajes y gasta saldo, unos céntimos.
Copia .env.example como .env y pon tu clave. El flujo de GitHub no lo ejecuta.
"""

from pathlib import Path

from profesor import CONJUNTO, etiqueta, leer, preguntar_todos, texto

def main():
    for nombre in ("prueba", "validacion"):
        filas = leer(CONJUNTO / f"{nombre}.jsonl")
        dichas = preguntar_todos(filas)
        bien = sum(dicha == etiqueta(f) for dicha, f in zip(dichas, filas))
        print(f"El profesor acierta {bien} de {len(filas)} en {nombre}.jsonl")
        for fila, dicha in zip(filas, dichas):
            if dicha != etiqueta(fila):
                print(f"- dice {dicha}, era {etiqueta(fila)}: {texto(fila)}")


if __name__ == "__main__":
    main()
