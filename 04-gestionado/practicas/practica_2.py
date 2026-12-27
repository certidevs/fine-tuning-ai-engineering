"""Práctica 2: elegir opción según las restricciones del caso.

La lección 04 comparó cinco opciones para tres casos de empresa y descartó las
que no cumplían las restricciones. Aquí se hace lo mismo con tres opciones y
unos números más pequeños.

Las opciones son tuplas `(por_cliente, horas, lleva_adaptador, salen_los_datos)`:

- `por_cliente`: dólares al año que cuesta atender a un cliente con esa opción.
- `horas`: horas de trabajo al año que pide (mantenimiento, cambios de catálogo).
- `lleva_adaptador`: si hace falta un ajuste por cliente o no.
- `salen_los_datos`: si los mensajes salen de la empresa o no.

Escribe `total(opcion, clientes, precio_hora)` con
`clientes * (por_cliente + horas * precio_hora)`, redondeado a dos decimales.

Escribe `descartadas(opciones, requiere_adaptador, permiten_salir)`, que
devuelve los nombres, en el orden del diccionario, de las opciones que no
cumplen: la que no lleva adaptador cuando se necesita uno, y la que hace salir
los datos cuando no se puede.

Escribe `ganadora(opciones, requiere_adaptador, permiten_salir, clientes,
precio_hora)`, que devuelve una tupla con el nombre de la opción más barata de
las que no están descartadas y su total. Si descarta todas, levanta `ValueError`
con el texto "sin opciones válidas". `total` levanta `ValueError` con
"clientes no positivos" si `clientes` es menor que 1.

La receta está en la lección 04 del módulo. Rellena las funciones donde pone
`raise NotImplementedError` y ejecuta:

    uv run python 04-gestionado/practicas/practica_2.py

Cuando pasen las comprobaciones de abajo, la práctica está hecha. La solución
está en soluciones/practica_2_resuelta.py.
"""

OPCIONES = {
    "instruccion": (120.0, 6, False, True),
    "gestion": (300.0, 32, True, True),
    "propio": (0.0, 40, False, False),
}


def total(opcion, clientes: int, precio_hora: float = 30.0) -> float:
    """Dólares al año de una opción para `clientes` clientes."""
    raise NotImplementedError


def descartadas(opciones, requiere_adaptador: bool, permiten_salir: bool) -> list:
    """Los nombres que no cumplen las restricciones del caso."""
    raise NotImplementedError


def ganadora(opciones, requiere_adaptador: bool, permiten_salir: bool,
             clientes: int, precio_hora: float = 30.0) -> tuple:
    """El nombre de la opción más barata y su total."""
    raise NotImplementedError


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

    # Sin adaptador por cliente y con permiso de sacar los datos, ninguna cae.
    assert descartadas(OPCIONES, False, True) == []
    # Cada cliente con su ajuste: caen las dos que no lo llevan.
    assert descartadas(OPCIONES, True, True) == ["instruccion", "propio"]
    # Los datos no pueden salir: caen las dos que los sacan.
    assert descartadas(OPCIONES, False, False) == ["instruccion", "gestion"]
    # Con las dos restricciones a la vez, no queda ninguna.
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

    # Si descarta todas, no hay ganadora.
    solo_propio = {"propio": OPCIONES["propio"]}
    try:
        ganadora(solo_propio, True, False, 5, 30.0)
    except ValueError as error:
        assert "sin opciones válidas" in str(error), str(error)
    else:
        raise AssertionError("ganadora() con todas descartadas no ha fallado")

    print("Práctica superada: las restricciones descartan y el precio decide.")


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError:
        raise SystemExit(
            "Quedan funciones sin resolver en esta práctica: rellena las que"
            " todavía ponen `raise NotImplementedError`. El enunciado está al"
            " principio del fichero y la solución, en soluciones/."
        )
