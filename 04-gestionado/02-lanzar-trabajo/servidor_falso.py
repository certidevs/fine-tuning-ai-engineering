"""Un servicio de ajuste de mentira, para ensayar sin gastar.

Imita las tres órdenes que usa `seguir.py` y `lanzar.py` contra un servicio de
ajuste: ver un trabajo, ver sus eventos y ver sus métricas. Cada identificador
contiene una historia distinta: `ft-bien` termina bien, `ft-memoriza` termina
con la validación empeorando, `ft-cola` se queda en cola y `ft-falla` acaba en
error.

Arráncalo y apúntate el PID para poder cerrarlo después:

    uv run python 04-gestionado/02-lanzar-trabajo/servidor_falso.py
    echo $!

O con uvicorn, si lo prefieres:

    uv run uvicorn servidor_falso:app --app-dir 04-gestionado/02-lanzar-trabajo --port 8799

No llama a ninguna API ni necesita clave: todo está escrito a mano aquí.
"""

from fastapi import FastAPI

app = FastAPI()


def evento(tipo, mensaje):
    return {"object": "fine-tune-event", "type": tipo, "message": mensaje, "created_at": ""}


def medidas(*pasos):
    lista = []
    for paso, entrenamiento, validacion in pasos:
        lista.append({"train/global_step": paso, "train/loss": entrenamiento})
        lista.append({"train/global_step": paso, "eval/loss": validacion})
    return lista


ACEPTADO = evento("job_pending", "Trabajo aceptado")
EMPIEZA = evento("training_start", "Empieza el entrenamiento")
LISTO = evento("job_complete", "Modelo subido")
TRABAJOS = {
    "ft-bien": {
        "estados": ["pending", "queued", "running", "uploading", "completed"],
        "eventos": [ACEPTADO, EMPIEZA, LISTO],
        "medidas": medidas((35, 0.41, 0.44), (70, 0.12, 0.19), (105, 0.05, 0.14)),
    },
    "ft-memoriza": {
        "estados": ["running", "completed"],
        "eventos": [ACEPTADO, EMPIEZA, LISTO],
        "medidas": medidas((35, 0.38, 0.42), (70, 0.06, 0.31), (105, 0.01, 0.55)),
    },
    "ft-cola": {"estados": ["queued"], "eventos": [ACEPTADO], "medidas": []},
    "ft-falla": {
        "estados": ["pending", "running", "error"],
        "eventos": [ACEPTADO, evento("job_error", "No se pudo leer el fichero de datos")],
        "medidas": [],
    },
}
consultas = {}
lanzados = []


@app.get("/v1/fine-tunes/models/limits")
def limites():
    return {}


@app.post("/v1/fine-tunes/estimate-price")
def precio():
    return {"estimation_available": False}


@app.get("/v1/fine-tunes")
def listar():
    return {"data": lanzados}


@app.post("/v1/fine-tunes")
def crear(pedido: dict):
    nuevo = {"id": f"ft-{len(lanzados) + 1:04}", "status": "pending", "user_id": "yo"}
    lanzados.append(nuevo | {"suffix": pedido["suffix"]})
    return nuevo


@app.get("/v1/fine-tunes/{trabajo}")
def ver(trabajo: str):
    estados = TRABAJOS[trabajo]["estados"]
    paso = consultas[trabajo] = consultas.get(trabajo, -1) + 1
    return {"id": trabajo, "status": estados[min(paso, len(estados) - 1)], "user_id": "yo"}


@app.get("/v1/fine-tunes/{trabajo}/events")
def eventos(trabajo: str):
    return {"data": TRABAJOS[trabajo]["eventos"]}


@app.get("/v1/fine-tunes/{trabajo}/metrics")
def metricas(trabajo: str):
    return {"metrics": TRABAJOS[trabajo]["medidas"]}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8799)