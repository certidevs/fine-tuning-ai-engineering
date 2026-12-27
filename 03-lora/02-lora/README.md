# 02. LoRA

`lora.ipynb` muestra, con matrices pequeñas, por qué el cambio de LoRA son dos
matrices y no una del tamaño del modelo; después cuenta las capas lineales del
modelo, mide los parámetros entrenables según las capas elegidas y guarda un
adaptador por rango para ver cuánto pesa. Termina cargando la misma base en
4 bits.

`rangos.py` entrena un adaptador con los rangos 4, 8 y 32 sobre quince ejemplos
y mide los aciertos en validación, sin entrenar como referencia. Guarda cada
resultado en `registros/rango-NN.json` para no repetir la corrida.

```bash
uv run python 03-lora/02-lora/rangos.py
```

Los dos descargan `Qwen/Qwen3.5-0.8B` y trabajan en la CPU: no gastan API, pero
tardan. El flujo de GitHub no los ejecuta; comprueba que compilan.