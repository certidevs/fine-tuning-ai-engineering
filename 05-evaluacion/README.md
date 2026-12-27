# Módulo 05. Evaluación

Cuatro lecciones para decidir si un ajuste está bueno: medirlo en la tarea con
mensajes que el modelo no ha visto, comprobar que no ha roto otras tareas,
compararlo con las alternativas y escribir el informe con su decisión.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Evaluar el modelo ajustado en la tarea | [`01-evaluar-tarea`](01-evaluar-tarea/) | `evaluar_tarea.ipynb` |
| Regresiones: ¿el ajuste ha roto otra cosa? | [`02-regresiones`](02-regresiones/) | `regresiones.py` |
| Comparar las alternativas sobre la misma prueba | [`03-comparar`](03-comparar/) | `comparar.py` y `comparacion.json` |
| El informe de evaluación y su decisión | [`04-informe-de-evaluacion`](04-informe-de-evaluacion/) | `evaluar.py` y `regresiones.json` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run python 02-datos/04-preparar-conjunto/preparar.py
uv run python 03-lora/04-primer-ajuste/ajustar.py
```

La última orden entrena el adaptador que leen las lecciones 01, 02 y 03.

El flujo de GitHub ejecuta `comparar.py tabla`, `comparar.py errores`,
`comparar.py prompt` y todo `evaluar.py`, porque leen ficheros que ya están en
el repositorio y no descargan nada. Los cuadernos y las vistas `medir`,
`instruccion` y el modo por defecto de `regresiones.py` cargan el modelo: no se
ejecutan en el flujo, solo se comprueba que compilan.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): la sintaxis del módulo, en tabla.
- [`practicas/`](practicas/): tres prácticas nuevas para rellenar, con su
  solución en `practicas/soluciones/`. Ninguna descarga modelos ni llama a la
  API.
- [`plantillas/significancia.py`](plantillas/significancia.py): el intervalo de
  confianza de la ventaja entre dos modelos por remuestreo, con sus pruebas.