# Módulo 01. Fundamentos

Cuatro lecciones para decidir y preparar un ajuste: qué cambia en el modelo,
cuándo vale la pena frente al prompt y a la recuperación, qué tipos de ajuste
hay y cómo se calcula un caso de decisión con números.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué es el ajuste fino y qué cambia en el modelo | [`01-introduccion`](01-introduccion/) | `datos.py`, `ajustar.py` y `resultados.py` |
| Prompt, recuperación o ajuste fino: cómo decidir | [`02-prompt-rag-o-ajuste`](02-prompt-rag-o-ajuste/) | `palancas.py` y `etiquetas.py` |
| Ajuste supervisado, por refuerzo y destilación | [`03-tipos-de-ajuste`](03-tipos-de-ajuste/) | `formatos.py`, `puntuar.py` y `trampa.py` |
| Analizar tres casos y decidir | [`04-caso-de-decision`](04-caso-de-decision/) | `decidir.py` y `tarifas.json` |

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Tres lecciones descargan `Qwen/Qwen3.5-0.8B` para entrenar o medir en local.
Es gratis, pero el modelo ocupa varios GB y la ejecución tarda: el flujo de
GitHub no las ejecuta, solo comprueba que compilan. `datos.py`, `etiquetas.py`,
`formatos.py`, `puntuar.py`, `trampa.py` y los modos `casos`, `sensibilidad` y
`umbral` de `decidir.py` sí se ejecutan en el flujo.

Además de las lecciones, esta carpeta tiene tres extras:

- [`chuleta.md`](chuleta.md): la sintaxis del módulo, en tabla.
- [`practicas/`](practicas/): tres prácticas nuevas para rellenar, con su
  solución en `practicas/soluciones/`.
- [`plantillas/evaluador.py`](plantillas/evaluador.py): un evaluador con su
  informe, listo para llevar a un proyecto propio.