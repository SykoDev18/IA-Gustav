#!/usr/bin/env python3

'''
    pip install Flask
    
'''

from flask import Flask, request

app = Flask(__name__)

# Función de cálculo (puede ser cualquier lógica)
def calcular_suma(a, b):
    return a + b

@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    formulario_html = """
        <h1>Calculadora de Suma</h1>
        <form method="POST">
            <label>Número 1:</label>
            <input type="text" name="num1" required><br><br>
            
            <label>Número 2:</label>
            <input type="text" name="num2" required><br><br>
            
            <input type="submit" value="Calcular">
        </form>
    """

    if request.method == 'POST':
        try:
            num1 = float(request.form.get('num1'))
            num2 = float(request.form.get('num2'))
            resultado = calcular_suma(num1, num2)
        except ValueError:
            resultado = "Error: ingresa números válidos."

    if resultado is not None:
        formulario_html += f"<h2>Resultado: {resultado}</h2>"

    return formulario_html

if __name__ == '__main__':
    app.run(debug=True)
