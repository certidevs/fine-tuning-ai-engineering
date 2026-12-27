# 03. Montar el entorno

`entorno.ipynb` carga el modelo y mide cuánto ocupa, pregunta con una
instrucción, pega un adaptador LoRA y comprueba que solo se entrena ese
adaptador, y lanza dos pasos de entrenamiento con TRL. Las dos últimas celdas
son los errores típicos al montar el entorno: pasar el nombre del modelo donde
va el objeto y pedir un adaptador sobre una capa que no existe. Ejecútalas a
propósito para leer el mensaje.

Descarga `Qwen/Qwen3.5-0.8B`: no gasta API, pero tarda. El flujo de GitHub no
lo ejecuta; comprueba que compila.