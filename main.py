from flask import Flask, request, render_template

app = Flask(__name__)


@app.route('/soma/<int:num1>/<int:num2>')
def soma(num1, num2):
    resultado = num1 + num2
    return f"A soma de {num1} e {num2} é {resultado}"



@app.route('/contato')
def contact():
     return "Bem-vindo ao meu site: suporte@email.com"

@app.route('/pesquisar', methods=['GET', 'POST'])
def pesquisar():
    if  request.method == 'POST':
        termo_pesquisa =  request.form.get('termo')
        return f"Você pesquisou por: {termo_pesquisa}"

    return "Digite um termo para pesquisar: "
    
@app.route('/')
def minha_pagina():
    return render_template('index.html')

@app.route('/')
def index():
    return '<h1>Home</h1><a href="/perfil">Ir para o Perfil</a>'

@app.route('/perfil')
def perfil():
    usuario_info = {
        "nome": "Matheus",
        "idade": 28,
        "profissao": "Desenvolvedora",
        "is_premium": True,
        "cidade": "Belo Horizonte",
        "estado": "MG",
        "hobby": "programação",
        "linguagem": "Python",
        "experiencia": "1 anos",
        "bio": "gosto de tecnologia e andar."
    }
    return render_template('perfil.html', usuario=usuario_info)

@app.route('/tarefas')
def tarefas():
    minhas_tarefas = [
        "Estudar Python",
        "Fazer exercícios",
        "Ler um livro",
        "Assistir alguns videos de programação",
        "Praticar programação",
        "Fazer um projeto",
        "Ir para academia",
        "Arrumar a casa",
        "Estudar para a prova",
        "Fazer compras"
    ]
    return render_template('tarefas.html', tarefas=minhas_tarefas)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

