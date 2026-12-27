"""El lanzador de trabajos idempotente del módulo 04.

No llama a ninguna API: se le pasan los trabajos ya lanzados como datos.
"""

import pytest

from conftest import RAIZ, cargar_modulo

RUTA = RAIZ / "04-gestionado" / "plantillas" / "lanzar_ajuste.py"

DATOS = b'{"messages": [{"role": "user", "content": "Hola"}]}\n'
AJUSTES = {"model": "modelo", "n_epochs": 3}


@pytest.fixture
def modulo():
    return cargar_modulo("lanzar_ajuste", RUTA)


def test_la_huella_no_cambia_con_el_orden_de_los_ajustes(modulo):
    primera = modulo.huella(DATOS, {"n_epochs": 3, "model": "modelo"})
    segunda = modulo.huella(DATOS, {"model": "modelo", "n_epochs": 3})
    assert primera == segunda, "El orden de las claves no cambia el trabajo"
    assert len(primera) == 8


def test_cambiar_un_ajuste_cambia_la_huella(modulo):
    distinta = modulo.huella(DATOS, {"model": "modelo", "n_epochs": 4})
    assert distinta != modulo.huella(DATOS, AJUSTES)


def test_sin_datos_o_sin_ajustes_no_hay_huella(modulo):
    with pytest.raises(ValueError, match="sin datos"):
        modulo.huella(b"", AJUSTES)
    with pytest.raises(ValueError, match="sin ajustes"):
        modulo.huella(DATOS, {})


def test_un_trabajo_vivo_se_encuentra_y_una_no(modulo):
    sufijo = modulo.sufijo("brujula", "abcd1234")
    trabajos = [
        modulo.Trabajo("ft-0001", sufijo, "running"),
        modulo.Trabajo("ft-0002", "otro-sufijo", "completed"),
    ]
    hallado = modulo.en_marcha(trabajos, sufijo)
    assert hallado is not None and hallado.id == "ft-0001"
    # Un trabajo fallido o cancelado no cuenta: se puede relanzar.
    for estado in ("error", "cancelled"):
        muertos = [modulo.Trabajo("ft-0001", sufijo, estado)]
        assert modulo.en_marcha(muertos, sufijo) is None


def test_el_plan_decide_lanzar_o_no(modulo):
    sufijo = modulo.sufijo("brujula", modulo.huella(DATOS, AJUSTES))
    vacio = modulo.plan(DATOS, AJUSTES, [])
    assert vacio["lanzar"] is True and vacio["encontrado"] is None

    vivo = [modulo.Trabajo("ft-0007", sufijo, "queued")]
    repetido = modulo.plan(DATOS, AJUSTES, vivo)
    assert repetido["lanzar"] is False
    assert repetido["encontrado"] == "ft-0007"
    assert repetido["sufijo"] == sufijo


def test_decidir_mira_donde_toca_fondo_la_validacion(modulo):
    aprendiendo = modulo.curva([35, 70, 105], [0.44, 0.19, 0.14])
    assert modulo.decidir(aprendiendo) == ("sigue", 105)

    memoriza = modulo.curva([35, 70, 105], [0.42, 0.31, 0.55])
    veredicto, paso = modulo.decidir(memoriza)
    assert (veredicto, paso) == ("memoriza", 70)

    with pytest.raises(ValueError, match="sin pérdidas"):
        modulo.decidir({})
    with pytest.raises(ValueError, match="longitudes distintas"):
        modulo.curva([1, 2], [0.5])