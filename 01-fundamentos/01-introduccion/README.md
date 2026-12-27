# 01. Introducción

`datos.py`: cuenta los mensajes reales y comprueba que la Tienda Cabrales 3P
no está en el catálogo. `ajustar.py` entrena un adaptador LoRA con
Qwen3.5-0.8B en CPU y guarda la evidencia en `salida/`. `resultados.py` lee
esa evidencia y muestra el resumen, la comparación, la prueba y la pregunta de
precio.

```bash
uv run python 01-fundamentos/01-introduccion/datos.py
uv run python 01-fundamentos/01-introduccion/ajustar.py
uv run python 01-fundamentos/01-introduccion/resultados.py resumen
```

`ajustar.py` y `resultados.py` descargan el modelo (varios GB) y tardan: el
flujo de GitHub no los ejecuta, solo comprueba que compilan.