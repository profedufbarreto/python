from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/enviar", methods=["POST"])
def enviar():
    
    nome = request.form.get("nome")
    email = request.form.get("email")
    assunto = request.form.get("assunto")
    mensagem = request.form.get("mensagem")
    
    if not nome or not email or not assunto or not mensagem:
        return """
            <h1>Erro no envio!</h1>
            <p>Todos os campos são obrigatórios.</p>
            <a href="/">Voltar</a>
    """
    
    return f"""
        <h1>Mensagem enviada com sucesso!</h1>
        <h2>Dados recebidos:</h2>
        
        <p><strong>Nome:</strong> {nome}</p>
        <p><strong>E-mail:</strong> {email}</p>
        <p><strong>Assunto:</strong> {assunto}</p>
        <p><strong>Mensagem:</strong> {mensagem}</p>
        
        <a href="/">Voltar ao formulário</a>
    """
    
if __name__ == "__main__":
    app.run(debug=True)

    