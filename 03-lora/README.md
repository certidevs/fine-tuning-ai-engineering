# Módulo 03. LoRA

Cinco lecciones para ajustar un modelo abierto: qué ocurre dentro de un paso de
entrenamiento, qué es y qué cuesta un adaptador LoRA, cómo se monta el entorno,
cómo se lanza el primer ajuste y cómo se eligen los hiperparámetros.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Cómo se entrena: pérdida, épocas y tasa de aprendizaje | [`01-entrenamiento`](01-entrenamiento/) | `entrenamiento.ipynb` |
| LoRA: qué es, dónde se pega y cuánto cuesta | [`02-lora`](02-lora/) | `lora.ipynb` y `rangos.py` |
| Montar el entorno de ajuste | [`03-entorno`](03-entorno/) | `entorno.ipynb` |
| Tu primer ajuste | [`04-primer-ajuste`](04-primer-ajuste/) | `ajustar.py`, `probar.py` y `comparar.py` |
| Hiperparámetros: ejemplos, épocas, tasa y semilla | [`05-hiperparametros`](05-hiperparametros/) | `probar_valores.py` y `curvas.ipynb` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python 02-datos/04-preparar-conjunto/preparar.py
```

La última orden construye `entrenamiento.jsonl`, `validacion.jsonl` y
`prueba.jsonl`, que es lo que leen todas las lecciones de este módulo. Los
caminos ya apuntan ahí; no hace falta copiar nada.

Todo el módulo trabaja con `Qwen/Qwen3.5-0.8B` en la CPU: se descarga una vez
(varios GB) y después no gasta API. Como tarda, el flujo de GitHub no ejecuta
ningún cuaderno ni script que cargue el modelo; solo comprueba que compila. La
única pieza que llama a la API es `04-primer-ajuste/comparar.py`, con el
cliente de las pruebas se comprueba sin gastar.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): la sintaxis del módulo, en tabla.
- [`practicas/`](practicas/): tres prácticas nuevas para rellenar, con su
  solución en `practicas/soluciones/`. No descargan modelos ni llaman a la API.
- [`plantillas/plantilla_ajuste.py`](plantillas/plantilla_ajuste.py): un
  esqueleto de entrenamiento reproducible, con su ficha y sus pruebas.