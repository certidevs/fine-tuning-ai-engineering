# 01. Destilación

Destilar es usar las respuestas de un modelo grande para entrenar uno pequeño.
Cinco ficheros, en orden:

`profesor.py` pregunta a gpt-6-luna la categoría de doscientas variantes
sintéticas tres veces cada una y se queda con las que repiten. Guarda
`destilado.jsonl` y `personas.jsonl`.

`examen.py` nota al profesor en la prueba y en la validación.

`entrenar.py` entrena un adaptador con cada uno de los dos ficheros.

`medir.py` compara, en prueba y validación, el modelo sin ajustar, el adaptado
con las respuestas de la persona y el adaptado con las del profesor.

`caso.py` mira los mensajes donde discrepan y comprueba lo que dicen los dos
adaptadores en un mensaje que ninguno ha visto.

```bash
uv run python 06-despliegue/01-destilacion/profesor.py
uv run python 06-despliegue/01-destilacion/examen.py
uv run python 06-despliegue/01-destilacion/entrenar.py destilado.jsonl salida/destilado
uv run python 06-despliegue/01-destilacion/entrenar.py personas.jsonl salida/personas
uv run python 06-despliegue/01-destilacion/medir.py
uv run python 06-despliegue/01-destilacion/caso.py
```

`profesor.py` y `examen.py` llaman a la API y gastan saldo (unos céntimos en
total: seiscientas llamadas cortas y cincuenta y cinco preguntas). Los otros
tres descargan Qwen/Qwen3.5-0.8B y entrenan o miden en la CPU: no gastan API,
pero tardan. Ninguno se ejecuta en el flujo de GitHub; se comprueba que
compilan.