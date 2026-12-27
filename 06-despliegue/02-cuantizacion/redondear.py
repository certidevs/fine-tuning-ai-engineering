"""Código de la lección "Cuantización: menos memoria, misma tarea". Redondear pesos a pocos bits.

Un peso de 32 bits se guarda con cuatro u ocho valores distintos. Este script
redondea ocho pesos parecidos a cuatro bits, los recupera y mide el error, y
repite la cuenta con un peso muy grande para ver cómo el valor atípico estira
los escalones y multiplica el error.

    uv run python redondear.py

No descarga nada ni llama a la API: el flujo de GitHub lo ejecuta.
"""


def redondear(pesos, bits=4):
    """Índices, valores recuperados y tamaño del escalón."""
    escalones = 2**bits - 1
    minimo = min(pesos)
    paso = (max(pesos) - minimo) / escalones
    indices = [round((p - minimo) / paso) for p in pesos]
    vueltas = [minimo + i * paso for i in indices]
    return indices, vueltas, paso


if __name__ == "__main__":
    pesos = [0.42, -0.11, 0.07, -0.38, 0.15, 0.29, -0.02, -0.24]
    for lista in (pesos, pesos + [6.0]):
        indices, vueltas, paso = redondear(lista)
        print(f"{'peso':>6} {'índice':>6} {'recuperado':>10} {'error':>6}")
        for peso, indice, vuelta in zip(lista, indices, vueltas):
            error = abs(peso - vuelta)
            print(f"{peso:6.2f} {indice:6d} {vuelta:10.2f} {error:6.2f}")
        errores = [abs(p - v) for p, v in zip(pesos, vueltas)]
        print(f"Paso: {paso:.3f}. Error máximo en los ocho pesos: {max(errores):.3f}\n")
