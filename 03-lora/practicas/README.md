# Prácticas del módulo 03

Tres prácticas nuevas para rellenar, distintas de los ejemplos de la lección y
de sus retos evaluables. Ninguna descarga modelos ni llama a la API: se resuelven con
la aritmética del módulo y con los números que salen en las capturas.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Un paso de gradiente descendente a mano y la pérdida de cada tanda |
| `practica_2.py` | El plan de una corrida: pasos por época, pasos totales y minutos |
| `practica_3.py` | Cuántos números guarda un adaptador y qué rango cabe en un presupuesto |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta la práctica:

```bash
uv run python 03-lora/practicas/practica_1.py
uv run python 03-lora/practicas/practica_2.py
uv run python 03-lora/practicas/practica_3.py
```

Mientras queden funciones sin resolver, el script para con un
`NotImplementedError`. La solución de cada una está en `soluciones/`, y también
se puede ejecutar:

```bash
uv run python 03-lora/practicas/soluciones/practica_1_resuelta.py
uv run python 03-lora/practicas/soluciones/practica_2_resuelta.py
uv run python 03-lora/practicas/soluciones/practica_3_resuelta.py
```

El flujo de GitHub ejecuta las soluciones y comprueba que los enunciados
compilan.