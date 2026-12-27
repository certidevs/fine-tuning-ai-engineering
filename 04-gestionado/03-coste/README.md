# 03. Cuánto cuesta

`coste.ipynb` cuenta los tokens de una época, de una evaluación y del trabajo
completo; mide cuánta entrada llevan tres formas de preguntar (con ejemplos,
con instrucción sola y con un modelo ya ajustado) y, con las tarifas de
`tarifas.json`, calcula el coste del primer año por partes, el volumen a partir
del cual el ajustado sale a cuenta y su gráfico en escala logarítmica.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 04-gestionado/03-coste/coste.ipynb > /dev/null
```

Esa orden ejecuta todo el cuaderno, pero la celda de las tres formas de
preguntar llama a la API y gasta saldo: una llamada por mensaje y por variante,
unos céntimos. Copia `.env.example` como `.env` y pon tu clave antes. El flujo
de GitHub no ejecuta este cuaderno.

`tarifas.json` trae fecha y fuente de cada tarifa, porque cambian: compruébalas
antes de fiarte del resultado. Los supuestos (mensajes al día, precio de hora,
cambios de catálogo al año y horas de trabajo) están en el cuaderno y son
tuyos.