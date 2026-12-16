from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    
    nome = request.form.get("nome")
    email = request.form.get("email")
    idade = request.form.get("idade")
    curso = request.form.get("curso")
    
    return f"""
        <h1>Cadastro realizado!<h1>
        <p>Nome: {nome}</p>
        <p>E-mail: {email}</p>
        <p>Idade: {idade}</p>
        <p>Curso: {curso}</p>
        <a href="/">Voltar</a>
"""

if __name__ == "__main__":
    app.run(debug=True)
