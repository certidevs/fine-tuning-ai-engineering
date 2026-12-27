# 05. Mantenimiento

El modelo en producción se va quedando corto. Cinco programas para eso.

`modelo.py` reúne lo que usan los demás: leer un JSONL, leer un CSV de mensajes
con su categoría, cargar un adaptador y devolver los fallos.

`bicis.csv` son treinta mensajes nuevos, sobre bicicletas, ya etiquetados a
mano: simulan la llegada de un producto que el modelo no conoce.
`bicis-prueba.csv` son otros diez que se apartan para medir después.

`vigilar.py` mira cuántos aciertos hay cada semana sobre una muestra de veinte
y avisa por debajo de dieciocho. `instruccion.py` prueba si arreglarlo con una
frase más en la instrucción basta, y lo compara con gpt-6-luna. `reentrenar.py`
entrena una segunda versión con los mensajes nuevos. `comparar.py` mide las dos
versiones sobre la prueba, la validación y los mensajes de bicicleta que ninguna
ha visto. `configuracion.json` dice qué versión se sirve y cuál queda atrás.

```bash
uv run python 06-despliegue/05-mantenimiento/vigilar.py
uv run python 06-despliegue/05-mantenimiento/instruccion.py
uv run python 06-despliegue/05-mantenimiento/reentrenar.py
uv run python 06-despliegue/05-mantenimiento/comparar.py
```

Los tres adaptadores que se usan están en el repositorio o los crean estos
programas: `ajuste-v1`, el de la lección 04 del módulo 03, y `ajuste-v2`, el que
crea `reentrenar.py` aquí al lado.

Todos descargan o cargan el modelo en la CPU: no gastan API, pero tardan.
`instruccion.py` además llama a la API con los treinta mensajes de las
bicicletas y gasta unos céntimos. Ninguno se ejecuta en el flujo de GitHub; se
comprueba que compilan.