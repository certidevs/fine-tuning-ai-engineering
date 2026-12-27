"""Práctica 2: la calculadora de decisiones.

Antes de ajustar hay que calcular. Escribe las tres funciones de la
calculadora de Brújula, con la tarifa de la lección en `TARIFA`:

- `coste_anual(peticiones_dia, tokens_entrada, tokens_salida)`: dólares al
  año que cuesta esa tarea, contando entrada y salida por su tarifa.
- `ahorro_bruto(peticiones_dia, tokens_entrada, tokens_salida,
  tokens_prompt_corto)`: dólares al año que se ahorrarían si el prompt bajara
  a los tokens cortos, manteniendo la salida.
- `decision(datos)`: aplica los cinco filtros de la lección en orden y
  devuelve la decisión. `datos` es un diccionario con las claves
  `datos_cambian`, `tarea_estable`, `ejemplos_revisados`,
  `minimo_ejemplos`, `prompt_satisface_umbral`, `ahorro_bruto` y
  `coste_servicio_anual`.

Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-fundamentos/practicas/practica_2.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_2_resuelta.py.
"""

TARIFA = {"entrada_usd_por_millon": 0.1, "salida_usd_por_millon": 0.5}


def coste_peticion(tokens_entrada: int, tokens_salida: int) -> float:
    """Dólares de una petición con la tarifa de `TARIFA`."""
    raise NotImplementedError


def coste_anual(peticiones_dia: int, tokens_entrada: int,
                tokens_salida: int) -> float:
    """Dólares al año de esa tarea: coste por petición por 365 días."""
    raise NotImplementedError


def ahorro_bruto(peticiones_dia: int, tokens_entrada: int,
                 tokens_salida: int, tokens_prompt_corto: int) -> float:
    """Dólares al año que se ahorrarían con el prompt corto.

    La salida no cambia; solo baja la entrada.
    """
    raise NotImplementedError


def decision(datos: dict) -> str:
    """La decisión de la lección, aplicando los filtros en orden.

    Devuelve uno de estos textos exactos:

    - "NO ajustar: recuperar el documento vigente" (los datos cambian)
    - "NO ajustar: la tarea aún cambia" (la tarea no es estable)
    - "NO ajustar todavía: reunir y revisar más ejemplos" (faltan ejemplos)
    - "NO ajustar: la instrucción ya supera el umbral" (el prompt ya cumple)
    - "NO ajustar: el ahorro bruto no cubre el servicio" (no paga el servicio)
    - "SÍ a un experimento supervisado" (el resto de filtros pasa)
    """
    raise NotImplementedError


def quedan_sin_resolver():
    """Nombres de las funciones del fichero que siguen sin resolver."""
    import inspect
    import types

    return [
        nombre for nombre, objeto in list(globals().items())
        if isinstance(objeto, types.FunctionType)
        and objeto.__module__ == __name__
        and objeto is not quedan_sin_resolver
        and "NotImplementedError" in inspect.getsource(objeto)
    ]


if __name__ == "__main__":
    sin_resolver = quedan_sin_resolver()
    if sin_resolver:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: "
            + ", ".join(sin_resolver)
            + ". El enunciado está al principio del fichero y la solución,"
            " en soluciones/."
        )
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
