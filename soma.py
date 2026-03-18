from flask import Flask

app = Flask(__name__)


@app.route('/soma/<int:num1>/<int:num2>')
    resultado = num1 + num2
    return f"A soma de {num1} e {num2} é {resultado}"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
def soma(num1, num2):