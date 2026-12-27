"""Código de la lección "Lanzar y seguir un trabajo de ajuste": seguir un trabajo.

Pregunta el estado de un trabajo hasta que acaba o se cumple el plazo, lista
sus eventos y, si terminó, juzga las dos pérdidas: si la de validación empeora
con los pasos, el modelo memoriza y hay que quedarse en un punto anterior.

    uv run uvicorn servidor_falso:app --port 8799 &
    uv run python seguir.py ft-bien
    uv run python seguir.py ft-cola 5
    uv run python seguir.py ft-memoriza

Habla con el servicio de mentira de `servidor_falso.py`: no gasta nada ni
necesita clave. El flujo de GitHub levanta ese servicio y ejecuta este script.
"""

import sys
import time

from together import Together

cliente = Together(api_key="clave-falsa", base_url="http://127.0.0.1:8799")


def seguir(trabajo, plazo):
    """Espera el estado final y lista los eventos del trabajo."""
    estado, inicio = None, time.monotonic()
    while estado not in ("completed", "error", "cancelled"):
        nuevo = cliente.fine_tuning.retrieve(trabajo).status
        if nuevo != estado:
            print(f"estado: {nuevo}")
            estado = nuevo
        if time.monotonic() - inicio > plazo:
            print(f"sigue en {estado} tras {plazo} s: mira los eventos, no lo relances")
            break
        time.sleep(1)
    for evento in cliente.fine_tuning.list_events(trabajo).data:
        print(f"  {evento.type}: {evento.message}")
    return estado


def curva(medidas, clave):
    return {m["train/global_step"]: m[clave] for m in medidas if clave in m}


def juzgar(medidas):
    """Imprime las dos pérdidas por paso y dice si el modelo memoriza."""
    entreno, validacion = curva(medidas, "train/loss"), curva(medidas, "eval/loss")
    for paso, perdida in validacion.items():
        print(f"  paso {paso:3.0f}: entrenamiento {entreno[paso]:.2f}", end=", ")
        print(f"validación {perdida:.2f}")
    mejor = min(validacion, key=validacion.get)
    if mejor != max(validacion):  # el mejor paso no es el último
        print(f"MEMORIZA: la validación empeora a partir del paso {mejor:.0f}")
    else:
        print("SIGUE APRENDIENDO: ahora mídelo en la tarea")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Uso: python seguir.py <trabajo> [plazo_en_segundos]")
    trabajo = sys.argv[1]
    plazo = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    if seguir(trabajo, plazo) == "completed":
        juzgar(cliente.fine_tuning.list_metrics(trabajo).metrics)
