# 01. Cómo se entrena

`entrenamiento.ipynb` da un paso de entrenamiento a mano sobre un mensaje de
Brújula: puntúa la respuesta correcta, calcula la pérdida y el gradiente,
corrige los pesos y vuelve a medir. Después entrena veinte veces el mismo
ejemplo y mira cómo la pérdida de otros dos mensajes sube: sobreajuste. Al
final cuenta lotes, épocas y pasos, y compara tres tasas de aprendizaje.

Descarga `Qwen/Qwen3.5-0.8B` y entrena en la CPU. No gasta API, pero tarda: el
flujo de GitHub no lo ejecuta, solo comprueba que compila.