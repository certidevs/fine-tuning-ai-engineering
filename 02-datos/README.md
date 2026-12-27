# Módulo 02. Datos

Cuatro lecciones para construir el conjunto de entrenamiento: el formato de
los ejemplos, de dónde salen, cómo se audita su calidad y cómo se prepara y se
comprueba antes de entrenar.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Formato de los ejemplos y plantillas de conversación | [`01-formato-de-datos`](01-formato-de-datos/) | `formato.ipynb` |
| De dónde salen los ejemplos: registros, personas expertas y datos sintéticos | [`02-obtener-datos`](02-obtener-datos/) | `obtener.ipynb`, `generar_sinteticos.py` y `seleccionar_sinteticos.py` |
| Limpieza, equilibrio y fugas entre entrenamiento y prueba | [`03-calidad-de-datos`](03-calidad-de-datos/) | `auditar_calidad.py` |
| Preparar un conjunto de datos | [`04-preparar-conjunto`](04-preparar-conjunto/) | `preparar.py`, `comprobar.py` y `demostrar_errores.py` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Las lecciones 03 y 04 trabajan con las variantes sintéticas que produce la
lección 02 con la API. Esas variantes ya están en
[`../datos/generados/`](../datos/generados/), así que las lecciones 03 y 04 se
pueden ejecutar sin gastar. `preparar.py`, `comprobar.py` y
`demostrar_errores.py` se ejecutan en el flujo de GitHub; `obtener.ipynb`
también. Los que descargan un modelo de embeddings o llaman a la API
(`generar_sinteticos.py`, `seleccionar_sinteticos.py`, `auditar_calidad.py`,
`formato.ipynb`) no se ejecutan en el flujo.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): la sintaxis del módulo, en tabla.
- [`practicas/`](practicas/): tres prácticas nuevas para rellenar, con su
  solución en `practicas/soluciones/`.
- [`plantillas/cliente_reintentos.py`](plantillas/cliente_reintentos.py): un
  cliente con reintentos y registro, listo para llevar a un proyecto propio.