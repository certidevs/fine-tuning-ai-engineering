# 03. Tipos de ajuste

`formatos.py` muestra la forma de un ejemplo supervisado real y de un par de
preferencias redactado a mano. `puntuar.py` define la función de recompensa
estricta y la laxa; con `casos` muestra qué acepta la estricta. `trampa.py`
compara las dos funciones con respuestas tramposas.

```bash
uv run python 01-fundamentos/03-tipos-de-ajuste/formatos.py
uv run python 01-fundamentos/03-tipos-de-ajuste/puntuar.py casos
uv run python 01-fundamentos/03-tipos-de-ajuste/trampa.py
```

Ninguno de los tres descarga nada ni llama a ninguna API: el flujo de GitHub
los ejecuta.