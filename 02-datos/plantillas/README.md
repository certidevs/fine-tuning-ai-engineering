# Plantillas del módulo 02

Piezas listas para llevarse a un proyecto propio. El curso no las da: son el
tipo de código que aparece después de las lecciones.

| Pieza | Qué es | Pruebas |
|---|---|---|
| [`cliente_reintentos.py`](cliente_reintentos.py) | Un cliente con reintentos limitados, espera creciente y registro de cada intento; nunca imprime ni guarda claves | En `tests/test_cliente_reintentos.py` del repositorio |

Llévalo entero a tu proyecto y pásale la función de llamada de tu cliente:

```python
from cliente_reintentos import llamar_con_reintentos

respuesta = llamar_con_reintentos(lambda: cliente.responses.create(...))
```

Se ejecuta solo, con una demo de una llamada que falla dos veces:

```bash
uv run python 02-datos/plantillas/cliente_reintentos.py
```