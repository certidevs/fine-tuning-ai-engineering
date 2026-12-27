# 06. Lista de comprobación

Seis programas y un fichero de configuración para no publicar nada a medias.

`produccion.json` reúne lo que decide el equipo antes de publicar: la versión que
se publica y la anterior, el mínimo de aciertos que apaga el adaptador, el
volumen diario, la persona responsable y la fecha de la próxima revisión. Se
revisa como el código.

`contrato.py` pone el límite de texto en un fichero aparte, para que el servicio
y la revisión usen el mismo número.

`revisar.py` pasa los seis puntos: huellas de los datos y fugas de la prueba,
ficha completa, mínimo de aciertos en la tarea, regresiones de la versión
anterior, coste de la opción de reserva y servicio con límite, vuelta atrás y
revisión. `anotar.py` añade a la ficha la licencia del modelo de partida, que es
lo que hace fallar el punto del entrenamiento.

```bash
uv run python 06-despliegue/06-lista-de-comprobacion/contrato.py
uv run python 06-despliegue/06-lista-de-comprobacion/anotar.py
uv run python 06-despliegue/06-lista-de-comprobacion/revisar.py
```

`contrato.py` se ejecuta en el flujo de GitHub. `anotar.py` no descarga nada,
pero necesita el adaptador de la lección 04 del módulo 03. `revisar.py` descarga
el modelo y llama a la API con los diez mensajes de prueba para medir la opción
de reserva: gasta unos céntimos.