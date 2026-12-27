# Plantillas del módulo 03

Piezas listas para llevarse a un proyecto propio. El curso no las da: son el
tipo de código que aparece después de las lecciones.

| Pieza | Qué es | Pruebas |
|---|---|---|
| [`plantilla_ajuste.py`](plantilla_ajuste.py) | Un esqueleto de entrenamiento reproducible: los hiperparámetros en un sitio, las huellas SHA-256 de los datos, la ficha del adaptador y el reloj de la corrida. No importa torch ni peft, así que se prueba sin descargar modelos | En `tests/test_plantilla_ajuste.py` del repositorio |

Se lleva el fichero entero a tu proyecto y le pasas tu función de
entrenamiento:

```python
from plantilla_ajuste import Ajuste, lanzar

lanzar(Ajuste(modelo_base="Qwen/Qwen3.5-0.8B"),
       {"train": "entrenamiento.jsonl", "validation": "validacion.jsonl"},
       destino="salida/ajuste-v1", entrenar=mi_entrenar)
```

Sin `entrenar` solo escribe la ficha, que es lo que hacen las pruebas. Se
ejecuta solo así, con un JSONL que exista:

```bash
uv run python 03-lora/plantillas/plantilla_ajuste.py --datos ../02-datos/04-preparar-conjunto/entrenamiento.jsonl
```