# 01. Evaluar el modelo ajustado

`evaluar_tarea.ipynb` comprueba que los diez mensajes de prueba no se usaron al
entrenar, los contesta con el modelo de partida y con el ajustado, cuenta los
aciertos, monta la matriz de confusión de los dos y termina remuestreando la
ventaja para saber cuánto puede moverse solo por azar.

Necesita el adaptador de `03-lora/04-primer-ajuste/salida/ajuste-v1`, que guarda
`ajustar.py`, y el conjunto de `02-datos/04-preparar-conjunto`. Descarga el
modelo y trabaja en la CPU: no gasta API, pero tarda. El flujo de GitHub no lo
ejecuta; comprueba que compila.