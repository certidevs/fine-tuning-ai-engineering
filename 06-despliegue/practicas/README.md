# Prácticas del módulo 06

Tres prácticas nuevas para rellenar, distintas de los ejemplos de la lección y
de sus retos evaluables. Ninguna descarga modelos ni llama a la API: se calcula
memoria, se comprueban ficheros y se reparte la muestra semanal.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Cuánta memoria ocupa un modelo según los bits y cuánto se ahorra |
| `practica_2.py` | Los campos de la ficha, las huellas de los datos y la fecha de revisión |
| `practica_3.py` | La muestra semanal, sus aciertos, el aviso y el reparto |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta la práctica:

```bash
uv run python 06-despliegue/practicas/practica_1.py
uv run python 06-despliegue/practicas/practica_2.py
uv run python 06-despliegue/practicas/practica_3.py
```

Mientras queden funciones sin resolver, el script para con un
`NotImplementedError`. La solución de cada una está en `soluciones/`, y también
se puede ejecutar:

```bash
uv run python 06-despliegue/practicas/soluciones/practica_1_resuelta.py
uv run python 06-despliegue/practicas/soluciones/practica_2_resuelta.py
uv run python 06-despliegue/practicas/soluciones/practica_3_resuelta.py
```

El flujo de GitHub ejecuta las soluciones y comprueba que los enunciados
compilan.