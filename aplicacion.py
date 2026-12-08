from flask import Flask, render_template, request


aplicacion = Flask(__name__, template_folder="plantillas", static_folder="estaticos")


def calcular(primer_numero, segundo_numero, operacion):
    if operacion == "suma":
        return primer_numero + segundo_numero
    if operacion == "resta":
        return primer_numero - segundo_numero
    if operacion == "multiplicacion":
        return primer_numero * segundo_numero
    if operacion == "division":
        if segundo_numero == 0:
            raise ValueError("No se puede dividir entre cero.")
        return primer_numero / segundo_numero
    raise ValueError("Selecciona una operación válida.")


@aplicacion.route("/", methods=["GET", "POST"])
def inicio():
    resultado = None
    error = None
    primer_numero = request.form.get("primer_numero", "")
    segundo_numero = request.form.get("segundo_numero", "")
    operacion = request.form.get("operacion", "suma")

    if request.method == "POST":
        try:
            numero_uno = float(primer_numero)
            numero_dos = float(segundo_numero)
        except ValueError:
            error = "Ingresa dos números válidos."
        else:
            try:
                resultado = calcular(numero_uno, numero_dos, operacion)
            except ValueError as excepcion:
                error = str(excepcion)

    return render_template(
        "calculadora.html",
        primer_numero=primer_numero,
        segundo_numero=segundo_numero,
        operacion=operacion,
        resultado=resultado,
        error=error,
    )


if __name__ == "__main__":
    aplicacion.run(host="0.0.0.0", port=5000)
