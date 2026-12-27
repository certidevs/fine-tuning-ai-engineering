# Prácticas del módulo 04

Tres prácticas nuevas para rellenar, distintas de los ejemplos de la lección y
de sus retos evaluables. Ninguna descarga modelos ni llama a la API: todo son
números de tarifa y reglas de decisión, que es lo que se calcula en el módulo.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Cuántos tokens procesa un trabajo de ajuste y cuánto se paga, con su mínimo |
| `practica_2.py` | Descartar opciones que no cumplen las restricciones y elegir la más barata |
| `practica_3.py` | Ventanas facturadas, coste por token y el volumen donde se cruzan los dos cobros |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta la práctica:

```bash
uv run python 04-gestionado/practicas/practica_1.py
uv run python 04-gestionado/practicas/practica_2.py
uv run python 04-gestionado/practicas/practica_3.py
```

Mientras queden funciones sin resolver, el script para con un
`NotImplementedError`. La solución de cada una está en `soluciones/`, y también
se puede ejecutar:

```bash
uv run python 04-gestionado/practicas/soluciones/practica_1_resuelta.py
uv run python 04-gestionado/practicas/soluciones/practica_2_resuelta.py
uv run python 04-gestionado/practicas/soluciones/practica_3_resuelta.py
```

El flujo de GitHub ejecuta las soluciones y comprueba que los enunciados
compilan.