# Plantillas del módulo 01

Piezas listas para llevarse a un proyecto propio. El curso no las da: son el
tipo de código que aparece después de las lecciones.

| Pieza | Qué es | Pruebas |
|---|---|---|
| [`evaluador.py`](evaluador.py) | Un evaluador que puntúa predicciones de un clasificador y escribe su informe en Markdown y JSON | En `tests/test_evaluador.py` del repositorio |

Llévalo entero a tu proyecto y cambia las categorías por las tuyas. Se
ejecuta solo, con una demo de cinco predicciones:

```bash
uv run python 01-fundamentos/plantillas/evaluador.py
```