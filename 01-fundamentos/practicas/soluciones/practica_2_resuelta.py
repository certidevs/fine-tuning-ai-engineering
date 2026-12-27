"""Práctica 2 resuelta: la calculadora de decisiones.

Las mismas funciones y comprobaciones que practica_2.py, con las funciones
hechas.

    uv run python 01-fundamentos/practicas/soluciones/practica_2_resuelta.py
"""

TARIFA = {"entrada_usd_por_millon": 0.1, "salida_usd_por_millon": 0.5}


def coste_peticion(tokens_entrada: int, tokens_salida: int) -> float:
    return (
        tokens_entrada * TARIFA["entrada_usd_por_millon"] / 1_000_000
        + tokens_salida * TARIFA["salida_usd_por_millon"] / 1_000_000
    )


def coste_anual(peticiones_dia: int, tokens_entrada: int,
                tokens_salida: int) -> float:
    return coste_peticion(tokens_entrada, tokens_salida) * peticiones_dia * 365


def ahorro_bruto(peticiones_dia: int, tokens_entrada: int,
                 tokens_salida: int, tokens_prompt_corto: int) -> float:
    diferencia = coste_peticion(tokens_entrada, tokens_salida) - \
        coste_peticion(tokens_prompt_corto, tokens_salida)
    return diferencia * peticiones_dia * 365


def decision(datos: dict) -> str:
    if datos["datos_cambian"]:
        return "NO ajustar: recuperar el documento vigente"
    if not datos["tarea_estable"]:
        return "NO ajustar: la tarea aún cambia"
    if datos["ejemplos_revisados"] < datos["minimo_ejemplos"]:
        return "NO ajustar todavía: reunir y revisar más ejemplos"
    if datos["prompt_satisface_umbral"]:
        return "NO ajustar: la instrucción ya supera el umbral"
    if datos["ahorro_bruto"] <= datos["coste_servicio_anual"]:
        return "NO ajustar: el ahorro bruto no cubre el servicio"
    return "SÍ a un experimento supervisado"


if __name__ == "__main__":
    assert round(coste_anual(250, 1_000, 10), 2) == 9.58, "Revisa el cálculo anual"
    assert round(coste_anual(40, 800, 100), 2) == 1.90, "Revisa el cálculo anual"
    assert round(ahorro_bruto(50_000, 1_500, 10, 100), 2) == 2_555.0, "Mira el ahorro"
    assert round(ahorro_bruto(12_000, 1_500, 10, 100), 2) == 613.2, "Mira el ahorro"

    caso_cambiante = {
        "datos_cambian": True, "tarea_estable": False,
        "ejemplos_revisados": 40, "minimo_ejemplos": 400,
        "prompt_satisface_umbral": False, "ahorro_bruto": 1.0,
        "coste_servicio_anual": 0,
    }
    assert decision(caso_cambiante) == "NO ajustar: recuperar el documento vigente"

    caso_faltan_ejemplos = {
        "datos_cambian": False, "tarea_estable": True,
        "ejemplos_revisados": 40, "minimo_ejemplos": 400,
        "prompt_satisface_umbral": False, "ahorro_bruto": 100.0,
        "coste_servicio_anual": 0,
    }
    assert decision(caso_faltan_ejemplos) == "NO ajustar todavía: reunir y revisar más ejemplos"

    caso_experimento = {
        "datos_cambian": False, "tarea_estable": True,
        "ejemplos_revisados": 400, "minimo_ejemplos": 400,
        "prompt_satisface_umbral": False, "ahorro_bruto": 2_555.0,
        "coste_servicio_anual": 500,
    }
    assert decision(caso_experimento) == "SÍ a un experimento supervisado"

    caso_no_cubre = {**caso_experimento, "ahorro_bruto": 400.0,
                     "coste_servicio_anual": 500}
    assert decision(caso_no_cubre) == "NO ajustar: el ahorro bruto no cubre el servicio"

    # El primer filtro manda: con datos que cambian, aunque falten ejemplos.
    assert decision({**caso_faltan_ejemplos, "datos_cambian": True}) == \
        "NO ajustar: recuperar el documento vigente"

    print("Práctica superada: la calculadora cuesta, ahorra y decide como la lección.")