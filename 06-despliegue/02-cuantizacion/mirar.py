"""Código de la lección "Cuantización: menos memoria, misma tarea". Mirar dentro del modelo cuantizado.

Carga el modelo en 8 y en 4 bits y mira qué tipo de capa y de pesos tienen una
capa lineal y los embeddings: la cuantización no toca todos los pesos por igual.

    uv run python mirar.py

Descarga el modelo y trabaja en la CPU: no gasta API, pero tarda. El flujo de
GitHub no lo ejecuta; comprueba que compila.
"""

from medir import NOMBRE, OPCIONES, AutoModelForCausalLM

for bits in ("8", "4"):
    modelo = AutoModelForCausalLM.from_pretrained(
        NOMBRE, device_map="cpu", **OPCIONES[bits])
    capa = modelo.model.layers[0].mlp.gate_proj
    tabla = modelo.get_input_embeddings()
    print(f"{bits} bits, una capa lineal: {type(capa).__name__}, "
          f"pesos en {type(capa.weight).__name__}")
    print(f"{bits} bits, los embeddings: {type(tabla).__name__}, "
          f"pesos en {tabla.weight.dtype}")

en_tabla = tabla.weight.numel() / 1e6
total = modelo.num_parameters() / 1e6
print(f"Embeddings: {en_tabla:.0f} de {total:.0f} millones de pesos")
