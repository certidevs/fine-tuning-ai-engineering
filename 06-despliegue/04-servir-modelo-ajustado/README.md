# 04. Servir el modelo ajustado

`servidor.py` es un servicio FastAPI con `GET /salud` y `POST /chat`. Recibe un
texto, contesta la categoría y la versión, y pone esa versión en la cabecera
`X-Version-Modelo`. Si el modelo dice algo que no está en la lista de categorías,
contesta 502 en vez de inventarse una categoría. Qué adaptador carga lo decide
`configuracion.json`.

`cliente.py` manda los veinte mensajes de prueba, de una en una y todos a la vez,
y mide tiempos, respuestas válidas y versiones. `limites.py` prueba lo que no
debería pasar: texto demasiado largo, una pregunta que no es de la tienda y una
instrucción para ignorar lo anterior.

```bash
uv run uvicorn servidor:app --app-dir 06-despliegue/04-servir-modelo-ajustado --port 8321 &
uv run python 06-despliegue/04-servir-modelo-ajustado/cliente.py
uv run python 06-despliegue/04-servir-modelo-ajustado/limites.py
```

El servicio carga el modelo en la CPU al arrancar: no gasta API, pero tarda unos
minutos. Cuando lo cierres, hazlo por su PID. El flujo de GitHub no ejecuta
esta lección; comprueba que compila.