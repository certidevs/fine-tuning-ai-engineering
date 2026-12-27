# 04. Abierto o gestionado

Cuatro comparaciones entre ajustar por tu cuenta y pagar el ajuste gestionado.

`propio.py` entrena dos adaptadores en la CPU, uno con la instrucción del
sistema y otro solo con el mensaje. `medir.py` mide aciertos y tiempo por
mensaje de gpt-6-luna, del modelo sin ajustar y de los dos adaptadores, y
compara tamaños. `casos.py` descarta las opciones que no cumplen las
restricciones de tres casos de empresa y dice cuál gana en cada uno.
`ventanas.py` calcula lo que cuesta un modelo importado según las peticiones
lleguen repartidas o agrupadas.

```bash
uv run python 04-gestionado/04-abierto-o-gestionado/propio.py
uv run python 04-gestionado/04-abierto-o-gestionado/propio.py --sin-instruccion
uv run python 04-gestionado/04-abierto-o-gestionado/medir.py
uv run python 04-gestionado/04-abierto-o-gestionado/casos.py
uv run python 04-gestionado/04-abierto-o-gestionado/ventanas.py
```

`propio.py` y `medir.py` descargan `Qwen/Qwen3.5-0.8B` y trabajan en la CPU;
`medir.py` además llama a la API con los diez mensajes de prueba y gasta unos
céntimos. El flujo de GitHub ejecuta `casos.py` y `ventanas.py`, que no
descargan nada ni llaman a nadie.