# 02. Cuantización

`redondear.py` hace en ocho pesos lo que hace la cuantización con todos: los
redondea a cuatro bits, los recupera y mide el error máximo. Lo repite con un
peso muy grande añadido para ver cómo estira los escalones.

`medir.py` carga el modelo con el adaptador en 32, 16, 8 y 4 bits y mide
megabytes, segundos por mensaje y aciertos. `mirar.py` mira dentro: qué tipo de
capa y de pesos quedan tras cuantizar.

```bash
uv run python 06-despliegue/02-cuantizacion/redondear.py
uv run python 06-despliegue/02-cuantizacion/medir.py 32 4
```

`redondear.py` no descarga nada ni llama a la API, así que el flujo de GitHub lo
ejecuta. Los otros dos cargan el modelo en la CPU: no gastan API, pero tardan,
y el flujo no los ejecuta. Necesitan el adaptador de
`03-lora/04-primer-ajuste/salida/ajuste-v1`.