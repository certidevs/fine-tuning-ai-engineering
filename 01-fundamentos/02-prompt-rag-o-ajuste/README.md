# 02. Prompt, recuperación o ajuste fino

`palancas.py` mide una cosa cada vez con Qwen3.5-0.8B en local: la respuesta con
y sin el documento de devoluciones, y el clasificador sin ejemplos y con
cinco. `etiquetas.py` normaliza mayúsculas, espacios y tildes antes de
comparar una categoría.

```bash
uv run python 01-fundamentos/02-prompt-rag-o-ajuste/palancas.py politica
uv run python 01-fundamentos/02-prompt-rag-o-ajuste/etiquetas.py
```

`palancas.py` descarga el modelo (varios GB) y tarda: el flujo de GitHub no lo
ejecuta, solo comprueba que compila. `etiquetas.py` sí se ejecuta.