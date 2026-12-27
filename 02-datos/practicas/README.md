# Prácticas del módulo 02

Tres prácticas nuevas para rellenar, distintas de los ejemplos de la lección y
de sus retos evaluables. Usan los datos de Brújula y lo enseñado en el módulo:
limpiar texto, repartir cuotas y auditar la procedencia de las sintéticas.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Quitar los números de pedido de un mensaje |
| `practica_2.py` | Repartir ochenta candidatas entre las semillas de cada categoría |
| `practica_3.py` | Auditar las sintéticas contra su origen y devolver los problemas |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta la práctica:

```bash
uv run python 02-datos/practicas/practica_1.py
uv run python 02-datos/practicas/practica_2.py
uv run python 02-datos/practicas/practica_3.py
```

Mientras queden funciones sin resolver, el script para con un
`NotImplementedError`. La solución de cada una está en `soluciones/`, y también
se puede ejecutar:

```bash
uv run python 02-datos/practicas/soluciones/practica_1_resuelta.py
uv run python 02-datos/practicas/soluciones/practica_2_resuelta.py
uv run python 02-datos/practicas/soluciones/practica_3_resuelta.py
```

El flujo de GitHub ejecuta las soluciones y comprueba que los enunciados
compilan. Ninguna práctica llama a la API ni descarga modelos.