# 02. Regresiones

Un ajuste fino puede arreglar la tarea y romper lo que el modelo ya sabía hacer.
`regresiones.py` pregunta seis sondas al modelo de partida, al ajustado y al
ajustado con el adaptador apagado, guarda las respuestas en `regresiones.json`
y compara: qué sonda pasa cada uno, qué tarea ha dejado de pasar el ajustado y
cuáles ha ganado.

```bash
uv run python 05-evaluacion/02-regresiones/regresiones.py
uv run python 05-evaluacion/02-regresiones/regresiones.py fuera
uv run python 05-evaluacion/02-regresiones/regresiones.py apagado
```

Las dos últimas vistas leen el `regresiones.json` que ya está escrito.

Necesita el adaptador de `03-lora/04-primer-ajuste/salida/ajuste-v1`. Descarga
Qwen/Qwen3.5-0.8B y trabaja en la CPU: no gasta API, pero tarda. El flujo de
GitHub no lo ejecuta; comprueba que compila.