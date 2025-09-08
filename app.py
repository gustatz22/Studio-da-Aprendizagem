from flask import Flask, render_template, request, redirect

app = Flask(__name__)

estoque = {}

@app.route("/")
def index():
    return render_template("index.html", estoque=estoque)

@app.route("/adicionar", methods=["POST"])
def adicionar():
    nome =request.form["produto"].strip()
    quantidade = request.form["quantidade"]

    if quantidade.isdigit():
        quantidade = int(quantidade)
        if nome in estoque:
            estoque[nome] += quantidade
        else:
            estoque[nome] = quantidade
    return redirect("/")

@app.route("/diminuir/<produto>", methods=["POST"])
def diminuir(produto):
    quantidade = request.form["quantidade_diminuir"]
    if quantidade.isdigit():
        quantidade = int(quantidade)
        if produto in estoque:
            estoque[produto] -= quantidade
            if estoque[produto] <= 0:
                del estoque[produto]
    return redirect("/")

@app.route("/excluir/<produto>", methods=["POST"])
def excluir(produto):
    if produto in estoque:
        del estoque[produto]
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
