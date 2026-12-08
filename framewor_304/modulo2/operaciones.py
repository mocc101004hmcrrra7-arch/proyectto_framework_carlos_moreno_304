from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/suma">suma</a>
    <br>
    '<a href="resta">resta</a>'
    <br>
    '<a href="multiplicasion">multiplicasion</a>'
    <br>
    '<a href="division">division</a>'
    """
@app.route("/suma")
def sumar():

    numero1 = 5
    numero2 = 3
    resultado = numero1 + numero2
    return f"""
    <h1>suma de numeros con flask y jinga</h1>
    <br>
    <h1>{numero1} + {numero2} ={resultado}</h1>
    """
@app.route("/resta")
def resta():

    numero1 = 5
    numero2 = 3
    resultado = numero1 - numero2
    return f"""
    <h1>resta de numeros con flask y jinga</h1>
    <br>
    <h1>{numero1} - {numero2} ={resultado}</h1>
    """
@app.route("/multiplicasion")
def multiplicar():

    numero1 = 5
    numero2 = 3
    resultado = numero1 * numero2
    return f"""
    <h1>multiplicasion de numeros con flask y jinga</h1>
    <br>
    <h1>{numero1} * {numero2} ={resultado}</h1>
    """
@app.route("/division")
def divicir():

    numero1 = 5
    numero2 = 3
    resultado = numero1 / numero2
    return f"""
    <h1>division de numeros con flask y jinga</h1>
    <br>
    <h1>{numero1} / {numero2} ={resultado}</h1>
    """            