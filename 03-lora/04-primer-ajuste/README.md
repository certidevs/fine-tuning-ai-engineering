# 04. Tu primer ajuste

`ajustar.py` entrena un adaptador LoRA con TRL sobre el conjunto de Brújula y
lo guarda en `salida/ajuste-v1`, con una `ficha.json` que apunta el modelo de
partida, los hiperparámetros y las huellas SHA-256 de los ficheros de datos.

`probar.py` compara, en los diez mensajes de prueba, lo que dice el modelo de
partida y lo que dice con el adaptador, y lista los fallos de validación.

`comparar.py` mide la referencia: cuántos aciertos saca gpt-6-luna con una
buena instrucción en esos mismos diez mensajes.

```bash
uv run python 03-lora/04-primer-ajuste/ajustar.py
uv run python 03-lora/04-primer-ajuste/probar.py
uv run python 03-lora/04-primer-ajuste/comparar.py
```

`ajustar.py` y `probar.py` descargan `Qwen/Qwen3.5-0.8B` y trabajan en la CPU:
no gastan API, pero tardan, así que el flujo no los ejecuta. `comparar.py` sí
llama a la API y gasta saldo (una llamada por mensaje, unos céntimos): cópialo
`.env.example` como `.env` antes de ejecutarlo. En el flujo se comprueba con un
cliente falso, en las pruebas.