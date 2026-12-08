import pytest

from aplicacion import calcular


@pytest.mark.parametrize(
    "primer_numero, segundo_numero, esperado",
    [
        (2, 3, 5),
        (-2, -3, -5),
        (-4, 7, 3),
        (0, 9, 9),
        (1.2, 2.4, 3.6),
        (0, 0, 0),
    ],
    ids=["positivos", "negativos", "signos_distintos", "con_cero", "decimales", "dos_ceros"],
)
def test_suma(primer_numero, segundo_numero, esperado):
    resultado = calcular(primer_numero, segundo_numero, "suma")

    assert resultado == pytest.approx(esperado)
