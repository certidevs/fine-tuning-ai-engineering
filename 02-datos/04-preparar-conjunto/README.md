# 04. Preparar un conjunto de datos

`preparar.py` convierte los 40 mensajes originales y las 360 variantes de
`datos/generados/` a JSONL, separa las tres partes por origen y guarda
`manifiesto.json` y `ficha_conjunto.md` aquí al lado. `comprobar.py` revisa
cada ejemplo y las huellas SHA-256. `demostrar_errores.py` inyecta cuatro
defectos en una copia temporal y comprueba que el comprobador los rechaza.

```bash
uv run python 02-datos/04-preparar-conjunto/preparar.py
uv run python 02-datos/04-preparar-conjunto/comprobar.py
uv run python 02-datos/04-preparar-conjunto/demostrar_errores.py
```

Ninguno descarga nada ni llama a la API: el flujo de GitHub los ejecuta. Los
ficheros que generan aquí no se suben.