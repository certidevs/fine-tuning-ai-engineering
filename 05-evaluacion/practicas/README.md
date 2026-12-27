# Prácticas del módulo 05

Tres prácticas nuevas para rellenar, distintas de los ejemplos de la lección y
de sus retos evaluables. Ninguna descarga modelos ni llama a la API: se trabaja
con respuestas ya escritas, que es lo que se hace al evaluar.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | La matriz de confusión, los aciertos por categoría y la peor de ellas |
| `practica_2.py` | Las sondas, qué pasa cada modelo y qué regresiones y mejoras hay |
| `practica_3.py` | Escribir la tabla del informe y su decisión de publicar |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta la práctica:

```bash
uv run python 05-evaluacion/practicas/practica_1.py
uv run python 05-evaluacion/practicas/practica_2.py
uv run python 05-evaluacion/practicas/practica_3.py
```

Mientras queden funciones sin resolver, el script para con un
`NotImplementedError`. La solución de cada una está en `soluciones/`, y también
se puede ejecutar:

```bash
uv run python 05-evaluacion/practicas/soluciones/practica_1_resuelta.py
uv run python 05-evaluacion/practicas/soluciones/practica_2_resuelta.py
uv run python 05-evaluacion/practicas/soluciones/practica_3_resuelta.py
```

El flujo de GitHub ejecuta las soluciones y comprueba que los enunciados
compilan.