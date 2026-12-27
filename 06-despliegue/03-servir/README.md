# 03. Servir el modelo

Cuatro programas para dejar el adaptador listo para servir.

`fusionar.py` contesta cincuenta y cinco mensajes con el adaptador suelto, fusiona
el adaptador en los pesos, guarda el modelo en `salida/fusionado`, lo vuelve a
leer de disco y comprueba que contesta lo mismo.

`tamanos.py` lista los ficheros del adaptador y del modelo fusionado con su
tamaño. `primera.py` cronometra la carga desde disco y la primera petición
frente a las cinco siguientes. `lotes.py` contesta dieciséis mensajes de una en
una y en un solo lote, y comprueba que el relleno no cambia las respuestas.

```bash
uv run python 06-despliegue/03-servir/fusionar.py
uv run python 06-despliegue/03-servir/tamanos.py
uv run python 06-despliegue/03-servir/primera.py
uv run python 06-despliegue/03-servir/lotes.py
```

Los cuatro descargan o cargan el modelo en la CPU: no gastan API, pero tardan.
El flujo de GitHub no los ejecuta; comprueba que compilan.