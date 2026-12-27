# 01. Formato de los ejemplos

`formato.ipynb`: convierte una fila de `datos/mensajes.csv` en un ejemplo
conversacional `prompt`/`completion`, mira la cadena de Qwen y prepara una
`SFTConfig` con la pérdida solo en la respuesta. Lee los datos de
`../../datos`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout formato.ipynb > /dev/null
```

Una celda descarga el tokenizador de Qwen (algunos MB): el flujo de GitHub no
ejecuta el cuaderno, comprueba que su código compila.