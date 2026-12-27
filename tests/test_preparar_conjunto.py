"""El conjunto de los módulos 03 a 06 y el resumen que lee su manifiesto.

No descarga nada ni llama a nadie: prepara el conjunto en una carpeta temporal
y vuelve a leerlo, que es el camino de `python preparar.py --resumen`.
"""

import json

import pytest

from conftest import RAIZ, cargar_modulo

RUTA = RAIZ / "02-datos" / "04-preparar-conjunto" / "preparar.py"


@pytest.fixture
def conjunto(tmp_path, monkeypatch):
    """Importa el preparador y lo deja escribiendo en una carpeta temporal."""
    modulo = cargar_modulo("preparar", RUTA)
    monkeypatch.setattr(modulo, "AQUI", tmp_path)
    monkeypatch.setattr("sys.argv", ["preparar.py"])
    return modulo


def test_preparar_escribe_las_tres_partes(conjunto, tmp_path):
    conjunto.main()
    for parte in conjunto.PARTES:
        ruta = tmp_path / f"{parte}.jsonl"
        assert ruta.exists(), f"Falta {parte}.jsonl"
        lineas = [json.loads(l) for l in ruta.read_text(encoding="utf-8").splitlines() if l]
        assert len(lineas) == json.loads(
            (tmp_path / "manifiesto.json").read_text(encoding="utf-8")
        )["recuentos"][parte]


def test_el_resumen_relee_el_manifiesto_que_escribio_preparar(conjunto, tmp_path, capsys):
    """El camino de `--resumen`: leer el manifiesto y contarlo otra vez."""
    conjunto.main()
    capsys.readouterr()

    conjunto.resumen()

    dicho = capsys.readouterr().out
    manifiesto = json.loads((tmp_path / "manifiesto.json").read_text(encoding="utf-8"))
    total = sum(manifiesto["recuentos"].values())
    for parte in conjunto.PARTES:
        assert f"{conjunto.nombre_parte(parte)}: {manifiesto['recuentos'][parte]}" in dicho
    assert f"Total final: {total} ejemplos" in dicho
    assert "Orígenes de validación:" in dicho


def test_el_argumento_resumen_solo_cuenta(conjunto, tmp_path, monkeypatch, capsys):
    """`python preparar.py --resumen` no vuelve a preparar nada: solo cuenta."""
    conjunto.main()
    capsys.readouterr()
    monkeypatch.setattr("sys.argv", ["preparar.py", "--resumen"])

    conjunto.main()

    dicho = capsys.readouterr().out
    manifiesto = json.loads((tmp_path / "manifiesto.json").read_text(encoding="utf-8"))
    assert f"Total final: {sum(manifiesto['recuentos'].values())} ejemplos" in dicho

    monkeypatch.setattr("sys.argv", ["preparar.py", "--otra"])
    with pytest.raises(SystemExit, match="Uso: python preparar.py"):
        conjunto.main()
