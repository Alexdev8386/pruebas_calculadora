from aplicacion import calcular


def test_suma():
    assert calcular(2, 3, "suma") == 5
