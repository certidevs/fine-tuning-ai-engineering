# 04. Informe de evaluación

`evaluar.py` escribe el informe de la evaluación: la tabla de las cuatro
alternativas, los fallos mensaje a mensaje, las cinco condiciones que hay que
cumplir para publicar y la decisión, con las huellas que hacen reproducible el
resultado.

```bash
uv run python 05-evaluacion/04-informe-de-evaluacion/evaluar.py
uv run python 05-evaluacion/04-informe-de-evaluacion/evaluar.py huellas
uv run python 05-evaluacion/04-informe-de-evaluacion/evaluar.py --mutar 37
```

Con `--mutar` borra una respuesta de la lista del ajustado y comprueba si el
evaluador lo nota: el del informe lo nota, el que perdona las respuestas vacías
no. Es la prueba de que una métrica sin comprobación miente.

No descarga modelos ni llama a la API, así que el flujo de GitHub lo ejecuta.
Lee el `comparacion.json` de la lección 03 y las respuestas de sondas de
`regresiones.json`, que en este repositorio están escritas a mano para poder
ejecutar el informe sin modelos; al ejecutar la lección 02 se sobrescriben con
las de una ejecución de verdad. El informe se escribe aquí al lado y no se sube.

Las sondas y la comprobación de respuestas las define la lección 02, así que
`evaluar.py` importa `regresiones` de `../02-regresiones/`: en el curso los dos
ficheros están en la misma carpeta y aquí no, de modo que esa carpeta se añade
al camino al arrancar. No hace falta copiar el fichero.

Con la prueba de diez mensajes del curso, la condición de los cien mensajes no
se cumple y el informe dice "no publicar todavía". Es el resultado honesto: la
prueba es pequeña.