# 03. Comparar alternativas

`comparar.py` mide cuatro alternativas sobre los mismos diez mensajes: el modelo
de partida, el mismo con cinco ejemplos en el prompt, el ajustado y gpt-6-luna
con instrucción. Repite cada pasada tres veces y se queda con la mediana. Guarda
todo en `comparacion.json`: respuestas, fallos, huellas de los ficheros y
memoria de cada modelo.

```bash
uv run python 05-evaluacion/03-comparar/comparar.py tabla
uv run python 05-evaluacion/03-comparar/comparar.py errores
uv run python 05-evaluacion/03-comparar/comparar.py prompt
```

Esas tres vistas leen el `comparacion.json` que viene con el repositorio y el
flujo de GitHub las ejecuta: no descargan nada ni llaman a nadie.

Las otras dos sí:

```bash
uv run python 05-evaluacion/03-comparar/comparar.py medir
uv run python 05-evaluacion/03-comparar/comparar.py instruccion
```

`medir` descarga Qwen/Qwen3.5-0.8B, necesita el adaptador de la lección 04 del
módulo 03 y llama a la API con los diez mensajes (unos céntimos).
`instruccion` descarga el modelo y no llama a la API. Ninguna de las dos se
ejecuta en el flujo. Ejecutar `medir` sobrescribe el `comparacion.json` del
repositorio con tus medidas.