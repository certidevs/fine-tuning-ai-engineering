# Plantillas del módulo 04

Piezas listas para llevarse a un proyecto propio. El curso no las da: son el
tipo de código que aparece después de las lecciones.

| Pieza | Qué es | Pruebas |
|---|---|---|
| [`lanzar_ajuste.py`](lanzar_ajuste.py) | Un lanzador de trabajos de ajuste que no repite el mismo trabajo: huella de los datos y los ajustes en el `suffix`, búsqueda del trabajo vivo y juicio de las dos pérdidas para saber dónde quedarse | En `tests/test_lanzar_ajuste.py` del repositorio |

Se lleva el fichero entero a tu proyecto y le pasas tu servicio:

```python
from lanzar_ajuste import Trabajo, plan

decision = plan(datos, {"n_epochs": 3}, [Trabajo("ft-0001", sufijo, "running")])
if decision["lanzar"]:
    trabajo = servicio.fine_tuning.create(training_file=..., suffix=decision["sufijo"])
```

`decidir` es la otra mitad: con la pérdida de validación por paso dice si el
modelo memoriza y desde dónde.

```bash
uv run python 04-gestionado/plantillas/lanzar_ajuste.py entrenamiento_servicio.jsonl
```

Esa orden no llama a ninguna API: solo mira el fichero.