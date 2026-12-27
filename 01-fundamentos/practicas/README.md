# Prácticas del módulo 01

Tres prácticas nuevas para rellenar, distintas de los ejemplos de la lección.
Usan los datos de Brújula y solo lo enseñado en el módulo: normalizar
etiquetas, coste por tarifa y separación del grupo de prueba.

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Cuándo dos etiquetas coinciden, perdonando mayúsculas, espacios y tildes |
| `practica_2.py` | La calculadora de costes y la decisión con sus cinco filtros |
| `practica_3.py` | Separar trabajo y prueba, y la cuenta estricta de aciertos |

El enunciado está al principio de cada fichero, en forma de comentario, y las
comprobaciones, al final. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta la práctica:

```bash
uv run python 01-fundamentos/practicas/practica_1.py
uv run python 01-fundamentos/practicas/practica_2.py
uv run python 01-fundamentos/practicas/practica_3.py
```

Mientras queden funciones sin resolver, el script para con un
`NotImplementedError`. La solución de cada una está en `soluciones/`, y también
se puede ejecutar:

```bash
uv run python 01-fundamentos/practicas/soluciones/practica_1_resuelta.py
uv run python 01-fundamentos/practicas/soluciones/practica_2_resuelta.py
uv run python 01-fundamentos/practicas/soluciones/practica_3_resuelta.py
```

El flujo de GitHub ejecuta las soluciones y comprueba que los enunciados
compilan. Ninguna práctica descarga modelos ni llama a la API.