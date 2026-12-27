# 02. Lanzar un trabajo de ajuste

Siete ficheros cortos que van en orden. `convertir.py` pasa el conjunto del
curso al formato `messages` que admite el servicio y lo escribe aquí al lado.
`comprobar_sdk.py` ejecuta la comprobación local del SDK; `revisar.py` es la
revisión propia, que exige esa forma y las categorías de la tienda.

`romper.py` escribe `roto.jsonl` con cinco líneas defectuosas para ver que el
revisor las señala todas con su motivo.

```bash
uv run python 04-gestionado/02-lanzar-trabajo/convertir.py
uv run python 04-gestionado/02-lanzar-trabajo/comprobar_sdk.py
uv run python 04-gestionado/02-lanzar-trabajo/revisar.py 04-gestionado/02-lanzar-trabajo/entrenamiento_servicio.jsonl
uv run python 04-gestionado/02-lanzar-trabajo/romper.py
uv run python 04-gestionado/02-lanzar-trabajo/revisar.py 04-gestionado/02-lanzar-trabajo/roto.jsonl
```

La última orden sale con 1 a propósito: es lo que le pasa a un fichero que no
cumple el formato, y así se comporta en un flujo de integración continua.

Para seguir y lanzar trabajos hace falta un servicio de ajuste, y aquí hay uno
de mentira, `servidor_falso.py`. Lévalo en una terminal y apunta el PID para
cerrarlo después:

```bash
uv run python 04-gestionado/02-lanzar-trabajo/servidor_falso.py
```

En otra terminal:

```bash
uv run python 04-gestionado/02-lanzar-trabajo/seguir.py ft-bien
uv run python 04-gestionado/02-lanzar-trabajo/seguir.py ft-memoriza
uv run python 04-gestionado/02-lanzar-trabajo/seguir.py ft-cola 5
uv run python 04-gestionado/02-lanzar-trabajo/seguir.py ft-falla
uv run python 04-gestionado/02-lanzar-trabajo/lanzar.py
uv run python 04-gestionado/02-lanzar-trabajo/lanzar.py
```

`seguir.py` espera el estado final, lista los eventos y juzga las dos pérdidas:
si la de validación empeora, dice desde dónde memoriza. `lanzar.py` pone en el
`suffix` una huella de los datos y los ajustes y, si el trabajo ya existe, no lo
repite: la segunda ejecución lo encuentra.

Ninguno de los siete gasta nada: hablan con el servicio de mentira, no con un
servicio de pago, y el flujo de GitHub los ejecuta todos.