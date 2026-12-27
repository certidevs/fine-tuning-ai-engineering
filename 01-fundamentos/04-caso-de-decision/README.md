# 04. Analizar tres casos y decidir

`decidir.py` calcula el coste anual, el ahorro bruto y la decisión explícita
de tres escenarios. La tarifa está en `tarifas.json`, un fichero aparte para
actualizarla sin tocar el código.

```bash
uv run python 01-fundamentos/04-caso-de-decision/decidir.py casos
uv run python 01-fundamentos/04-caso-de-decision/decidir.py sensibilidad
uv run python 01-fundamentos/04-caso-de-decision/decidir.py umbral
```

El modo `local` descarga el modelo (varios GB) y tarda: el flujo no lo
ejecuta. Los tres modos de arriba sí se ejecutan en el flujo.