# 05. Hiperparámetros

`probar_valores.py` entrena seis adaptadores cambiando una cosa cada vez
(ejemplos, épocas, tasa y semilla) y guarda en `registros/NN.json` los aciertos
y la curva de pérdidas. Si el registro ya existe, no entrena: lo lee.

`curvas.ipynb` dibuja esas curvas, dice en qué paso tocó fondo la validación y
cuánto mueve cada cambio respecto a la base.

```bash
uv run python 03-lora/05-hiperparametros/probar_valores.py
```

Descarga `Qwen/Qwen3.5-0.8B` y entrena seis veces en la CPU: no gasta API, pero
tarda horas. El flujo de GitHub no lo ejecuta; comprueba que compila.