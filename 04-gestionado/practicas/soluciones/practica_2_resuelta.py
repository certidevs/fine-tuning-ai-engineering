"""Práctica 2 resuelta: elegir opción según las restricciones del caso.

    uv run python 04-gestionado/practicas/soluciones/practica_2_resuelta.py
"""

OPCIONES = {
    "instruccion": (120.0, 6, False, True),
    "gestion": (300.0, 32, True, True),
    "propio": (0.0, 40, False, False),
}


def total(opcion, clientes: int, precio_hora: float = 30.0) -> float:
    """Dólares al año de una opción para `clientes` clientes."""
    if clientes < 1:
        raise ValueError("clientes no positivos")
    por_cliente, horas, _, _ = opcion
    return round(clientes * (por_cliente + horas * precio_hora), 2)


def descartadas(opciones, requiere_adaptador: bool, permiten_salir: bool) -> list:
    """Los nombres que no cumplen las restricciones del caso."""
    fuera = []
    for nombre, (_, _, lleva_adaptador, salen_los_datos) in opciones.items():
        if requiere_adaptador and not lleva_adaptador:
            fuera.append(nombre)
        elif not permiten_salir and salen_los_datos:
            fuera.append(nombre)
    return fuera


def ganadora(opciones, requiere_adaptador: bool, permiten_salir: bool,
             clientes: int, precio_hora: float = 30.0) -> tuple:
    """El nombre de la opción más barata y su total."""
    fuera = set(descartadas(opciones, requiere_adaptador, permiten_salir))
    vivas = {nombre: opcion for nombre, opcion in opciones.items() if nombre not in fuera}
    if not vivas:
        raise ValueError("sin opciones válidas")
    nombre = min(vivas, key=lambda n: total(vivas[n], clientes, precio_hora))
    return nombre, total(vivas[nombre], clientes, precio_hora)


CASOS_TOTAL = [
    # ((por_cliente, horas, lleva_adaptador, salen_los_datos), clientes, precio_hora), total
    ((120.0, 6, False, True), 1, 30.0, 300.0),
    ((0.0, 40, False, False), 20, 30.0, 24_000.0),
    ((300.0, 32, True, True), 3, 25.0, 3_300.0),
]


def main():
    for opcion, clientes, precio_hora, esperado in CASOS_TOTAL:
        obtenido = total(opcion, clientes, precio_hora)
        assert obtenido == esperado, (
            f"total({opcion}, {clientes}, {precio_hora}) devolvió {obtenido}"
            f" y debería devolver {esperado}"
        )

    assert descartadas(OPCIONES, False, True) == []
    assert descartadas(OPCIONES, True, True) == ["instruccion", "propio"]
    assert descartadas(OPCIONES, False, False) == ["instruccion", "gestion"]
    assert descartadas(OPCIONES, True, False) == ["instruccion", "gestion", "propio"]

    nombre, importe = ganadora(OPCIONES, False, True, 1, 30.0)
    assert (nombre, importe) == ("instruccion", 300.0), (
        f"Con un cliente gana la instrucción por 300, no {nombre} por {importe}"
    )
    nombre, importe = ganadora(OPCIONES, True, True, 20, 30.0)
    assert (nombre, importe) == ("gestion", 25_200.0), (
        f"Con veinte clientes y un ajuste por cliente gana el gestionado: {nombre} por {importe}"
    )

    for clientes_malos in (0, -3):
        try:
            total(OPCIONES["instruccion"], clientes_malos)
        except ValueError as error:
            assert "clientes no positivos" in str(error), str(error)
        else:
            raise AssertionError(f"total() con {clientes_malos} clientes no ha fallado")

    solo_propio = {"propio": OPCIONES["propio"]}
    try:
        ganadora(solo_propio, True, False, 5, 30.0)
    except ValueError as error:
        assert "sin opciones válidas" in str(error), str(error)
    else:
        raise AssertionError("ganadora() con todas descartadas no ha fallado")

    print("Práctica superada: las restricciones descartan y el precio decide.")


if __name__ == "__main__":
    main()