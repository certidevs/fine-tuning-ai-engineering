# Plantillas del módulo 06

Piezas listas para llevarse a un proyecto propio. El curso no las da: son el
tipo de código que aparece después de las lecciones.

| Pieza | Qué es | Pruebas |
|---|---|---|
| [`plantilla_servicio.py`](plantilla_servicio.py) | El núcleo de un servicio de modelo ajustado: contrato de la entrada, comprobación de la salida, cabecera de versión, salud y la cifra que apaga el adaptador. No importa modelos ni frameworks | En `tests/test_plantilla_servicio.py` del repositorio |

Se lleva el fichero entero a tu proyecto y le pasas tu modelo como una función:

```python
from plantilla_servicio import clasificar, salud

clasificar(mi_modelo, "Me han cobrado dos veces.", version="ajuste-v1")
```

Si el modelo dice algo que no está en la lista de categorías, `clasificar`
revienta con `RespuestaFuera` en vez de improvisar: quien monta el servicio lo
contesta con 502.

```bash
uv run python 06-despliegue/plantillas/plantilla_servicio.py
```

Esa orden usa un modelo de mentira escrito a mano: no descarga nada ni llama a
ninguna API.