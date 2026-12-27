# Plantillas del módulo 05

Piezas listas para llevarse a un proyecto propio. El curso no las da: son el
tipo de código que aparece después de las lecciones.

| Pieza | Qué es | Pruebas |
|---|---|---|
| [`significancia.py`](significancia.py) | El intervalo de confianza de la ventaja entre dos modelos por remuestreo, con su veredicto de si la ventaja es ruido. No importa modelos ni llama a la API | En `tests/test_significancia.py` del repositorio |

Se lleva el fichero entero a tu proyecto y le pasas las tres listas que ya
tienes de la evaluación:

```python
from significancia import concluye

veredicto, bajo, alto = concluye(ventaja(reales, dichas_base, dichas_ajustado))
if veredicto == "ruido":
    print("La prueba es pequeña: añade mensajes antes de decidir")
```

Semilla fija: la misma prueba da el mismo número siempre.

```bash
uv run python 05-evaluacion/plantillas/significancia.py
```