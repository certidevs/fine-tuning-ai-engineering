"""Código de la lección "Modelo abierto o servicio gestionado: comparar en un caso". Tres casos de empresa.

Descarta las opciones que no cumplen las restricciones del caso (si los datos
pueden salir, si cada cliente necesita su ajuste), suma el coste del primer año
de las que quedan y dice cuál gana en cada caso.

    uv run python casos.py

No llama a ninguna API ni descarga nada: el flujo de GitHub lo ejecuta. Las
tarifas y los supuestos están al principio del fichero; cámbialos por los
tuyos.
"""

# Tarifas en USD consultadas el 24 de diciembre de 2026
LUNA = (0.10, 0.50)  # por millón de tokens de entrada y de salida
NOVA = (0.035, 0.14)
MISTRAL = (0.11, 0.19)  # mistral-7b en Cloudflare Workers AI
NOVA_ALMACEN = 1.95  # al mes y por modelo guardado (misma tarifa por CMU importada)
MINUTO = 0.05718  # minuto activo de un modelo importado en Bedrock

# Supuestos: cámbialos por los tuyos
MENSAJES_DIA = 250
ENTRADA, SALIDA = 62.2, 6.3  # tokens por mensaje, con la instrucción
PRECIO_HORA = 30
SERVIDOR_MES = 50
HORAS_DOMINGOS = 48  # al año, mantener tu propio servidor
VENTANAS_DIA = 24  # tandas de 5 minutos en las que hay peticiones


def uso(precio):
    return MENSAJES_DIA * 365 * (ENTRADA * precio[0] + SALIDA * precio[1]) / 1e6


# nombre: (salen los datos, lleva adaptador, horas al año, coste por cliente, coste común)
OPCIONES = {
    "Instrucción en gpt-6-luna": (True, False, 6, uso(LUNA), 0),
    "Ajuste gestionado (Nova)": (True, True, 32, uso(NOVA) + NOVA_ALMACEN * 12, 0),
    "Abierto, cobrado por token": (True, True, 32, uso(MISTRAL), 0),
    "Abierto, cobrado por minuto": (
        True, True, 32, VENTANAS_DIA * 5 * 365 * MINUTO + NOVA_ALMACEN * 12, 0
    ),
    "Tu servidor y tus adaptadores": (
        False, True, 32, 0, SERVIDOR_MES * 12 + HORAS_DOMINGOS * PRECIO_HORA
    ),
}
CASOS = {
    "Pocos mensajes": {"clientes": 1, "datos_salen": True, "necesita_adaptador": False},
    "Datos que no pueden salir": {
        "clientes": 1, "datos_salen": False, "necesita_adaptador": False
    },
    "Veinte clientes": {"clientes": 20, "datos_salen": True, "necesita_adaptador": True},
}


def main():
    for caso, c in CASOS.items():
        print(f"{caso} (USD el primer año)")
        totales = {}
        for nombre, (salen, adaptador, horas, por_cliente, comun) in OPCIONES.items():
            if salen and not c["datos_salen"]:
                print(f"  {nombre:31} descartada: los datos saldrían")
            elif c["necesita_adaptador"] and not adaptador:
                print(f"  {nombre:31} descartada: cada cliente necesita su ajuste")
            else:
                totales[nombre] = comun + c["clientes"] * (por_cliente + horas * PRECIO_HORA)
                print(f"  {nombre:31} {totales[nombre]:>8.0f}")
        print(f"  Gana: {min(totales, key=totales.get)}")


if __name__ == "__main__":
    main()
