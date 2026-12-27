# Módulo 04. Ajuste gestionado

Cuatro lecciones para el ajuste que hace un proveedor: qué se puede pedir cuando
lo lanzas, cómo se revisa y se lanza un trabajo sin repetirlo, cuánto cuesta
frente a pagar por token y cuándo compensa frente a ajustar un modelo abierto.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué se puede pedir a un ajuste gestionado | [`01-ajuste-gestionado`](01-ajuste-gestionado/) | `gestionado.ipynb` |
| Lanzar un trabajo de ajuste | [`02-lanzar-trabajo`](02-lanzar-trabajo/) | `convertir.py`, `comprobar_sdk.py`, `revisar.py`, `romper.py`, `servidor_falso.py`, `seguir.py` y `lanzar.py` |
| Cuánto cuesta un ajuste gestionado | [`03-coste`](03-coste/) | `coste.ipynb` y `tarifas.json` |
| Abierto o gestionado | [`04-abierto-o-gestionado`](04-abierto-o-gestionado/) | `propio.py`, `medir.py`, `casos.py` y `ventanas.py` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python 02-datos/04-preparar-conjunto/preparar.py
```

La lección 02 se puede ensayar entera sin gastar: `servidor_falso.py` imita un
servicio de ajuste y `seguir.py` y `lanzar.py` hablan con él. El flujo de GitHub
la ejecuta. Las lecciones 01 y 03 llaman a la red (una página de documentación y
la API), así que el flujo no las ejecuta: comprueba que compilan. La lección 04
descarga el modelo de la lección anterior y `medir.py` gasta unos céntimos de
API.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): la sintaxis del módulo, en tabla.
- [`practicas/`](practicas/): tres prácticas nuevas para rellenar, con su
  solución en `practicas/soluciones/`. Ninguna descarga modelos ni llama a la
  API.
- [`plantillas/lanzar_ajuste.py`](plantillas/lanzar_ajuste.py): un lanzador de
  trabajos idempotente, con su seguimiento por estado y sus pruebas.