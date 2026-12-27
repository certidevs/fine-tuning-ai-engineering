# 02. De dónde salen los ejemplos

`obtener.ipynb` separa los treinta mensajes de trabajo de los diez reservados
para la prueba y lee la muestra de `datos/generados/`. No llama a la API: el
flujo la ejecuta. `generar_sinteticos.py` genera variantes con gpt-6-luna:
**esto gasta saldo** (la muestra es una llamada y la tanda completa treinta,
unos 0,01 USD). Copia `.env.example` como `.env` y pon tu clave.
`seleccionar_sinteticos.py` quita redundancia con un modelo de embeddings
pequeño (lo descarga; no gasta API).

```bash
uv run python 02-datos/02-obtener-datos/generar_sinteticos.py --muestra
uv run python 02-datos/02-obtener-datos/seleccionar_sinteticos.py
```

El flujo no llama a la API: las pruebas ejecutan el generador con un cliente
falso. Los scripts de embeddings solo se comprueban de que compilan y su
lógica.