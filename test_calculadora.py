import pytest

from aplicacion import aplicacion, calcular


@pytest.fixture
def cliente():
    with aplicacion.test_client() as cliente:
        yield cliente


@pytest.mark.parametrize(
    "operacion, primer_numero, segundo_numero, esperado",
    [
        ("resta", 8, 3, 5),
        ("resta", -4, -2, -2),
        ("resta", 1.5, 0.5, 1),
        ("resta", 0, 4, -4),
        ("multiplicacion", 4, 3, 12),
        ("multiplicacion", -3, 2, -6),
        ("multiplicacion", 1.5, 0.2, 0.3),
        ("multiplicacion", 0, 5, 0),
        ("division", 8, 2, 4),
        ("division", -9, 3, -3),
        ("division", 1, 4, 0.25),
        ("division", 0, 5, 0),
    ],
    ids=[
        "resta_positivos",
        "resta_negativos",
        "resta_decimales",
        "resta_desde_cero",
        "multiplicacion_positivos",
        "multiplicacion_negativo",
        "multiplicacion_decimales",
        "multiplicacion_por_cero",
        "division_exacta",
        "division_negativa",
        "division_decimal",
        "division_de_cero",
    ],
)
def test_operaciones(operacion, primer_numero, segundo_numero, esperado):
    resultado = calcular(primer_numero, segundo_numero, operacion)

    assert resultado == pytest.approx(esperado)


@pytest.mark.parametrize("divisor", [0, -0.0], ids=["cero", "cero_negativo"])
def test_division_entre_cero(divisor):
    with pytest.raises(ValueError, match=r"^No se puede dividir entre cero\.$"):
        calcular(8, divisor, "division")


@pytest.mark.parametrize("operacion", ["potencia", ""], ids=["desconocida", "vacia"])
def test_operacion_invalida(operacion):
    with pytest.raises(ValueError, match=r"^Selecciona una operación válida\.$"):
        calcular(2, 3, operacion)


def test_pagina_muestra_el_formulario(cliente):
    respuesta = cliente.get("/")
    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert respuesta.mimetype == "text/html"
    assert 'name="primer_numero"' in contenido
    assert 'name="segundo_numero"' in contenido
    assert 'name="operacion"' in contenido
    assert "Calcular" in contenido
    assert "Resultado:" not in contenido


@pytest.mark.parametrize(
    "operacion, primer_numero, segundo_numero, esperado",
    [
        ("suma", "2", "3", "5.0"),
        ("resta", "2", "3", "-1.0"),
        ("multiplicacion", "1.5", "2", "3.0"),
        ("division", "1", "4", "0.25"),
        ("resta", "3", "3", "0.0"),
    ],
    ids=["suma", "resta_negativa", "multiplicacion_decimal", "division_decimal", "resultado_cero"],
)
def test_formulario_muestra_resultado(
    cliente, operacion, primer_numero, segundo_numero, esperado
):
    respuesta = cliente.post(
        "/",
        data={
            "primer_numero": primer_numero,
            "segundo_numero": segundo_numero,
            "operacion": operacion,
        },
    )
    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert f"Resultado: {esperado}" in contenido
    assert 'class="error"' not in contenido


@pytest.mark.parametrize(
    "datos",
    [
        {"primer_numero": "texto", "segundo_numero": "3", "operacion": "suma"},
        {"primer_numero": "2", "segundo_numero": "texto", "operacion": "suma"},
        {"primer_numero": "", "segundo_numero": "3", "operacion": "suma"},
        {},
    ],
    ids=["primer_numero_invalido", "segundo_numero_invalido", "numero_vacio", "sin_datos"],
)
def test_formulario_rechaza_numeros_invalidos(cliente, datos):
    respuesta = cliente.post("/", data=datos)
    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert "Ingresa dos números válidos." in contenido
    assert 'role="alert"' in contenido
    assert "Resultado:" not in contenido


@pytest.mark.parametrize(
    "operacion, segundo_numero, mensaje",
    [
        ("division", "0", "No se puede dividir entre cero."),
        ("potencia", "2", "Selecciona una operación válida."),
    ],
    ids=["division_entre_cero", "operacion_invalida"],
)
def test_formulario_muestra_error(cliente, operacion, segundo_numero, mensaje):
    respuesta = cliente.post(
        "/",
        data={
            "primer_numero": "8",
            "segundo_numero": segundo_numero,
            "operacion": operacion,
        },
    )
    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert mensaje in contenido
    assert 'role="alert"' in contenido
    assert "Resultado:" not in contenido


def test_formulario_conserva_datos_al_mostrar_error(cliente):
    respuesta = cliente.post(
        "/",
        data={"primer_numero": "8", "segundo_numero": "0", "operacion": "division"},
    )
    contenido = respuesta.get_data(as_text=True)

    assert respuesta.status_code == 200
    assert 'value="8"' in contenido
    assert 'value="0"' in contenido
    assert 'value="division" selected' in contenido
    assert "No se puede dividir entre cero." in contenido
