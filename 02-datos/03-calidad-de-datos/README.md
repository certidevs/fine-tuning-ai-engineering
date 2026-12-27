# 03. Calidad de los datos

`auditar_calidad.py` mide con un clasificador diagnóstico de un vecino más
próximo: pares cercanos por coseno, fugas de origen entre entrenamiento y
validación, ruido en las etiquetas y clases desiguales. Lee
`datos/mensajes.csv` y `datos/generados/sinteticos.csv`.

```bash
uv run python 02-datos/03-calidad-de-datos/auditar_calidad.py --pares
uv run python 02-datos/03-calidad-de-datos/auditar_calidad.py --particiones
```

También tiene los modos `--ruido` y `--equilibrio`. Descarga un modelo de
embeddings (no gasta API): el flujo no lo ejecuta; comprueba que compila y su
lógica.