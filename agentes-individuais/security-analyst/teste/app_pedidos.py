# Sistema de Pedidos e Estoque - API (versão de teste)
# Linguagem: Python 3 + Flask + SQLite

from flask import Flask, request, session, jsonify, render_template_string
import sqlite3
import logging

app = Flask(__name__)
app.secret_key = "minha-chave-super-secreta-123"

DB_PATH = "pedidos.db"
SENHA_ADMIN = "admin@2024"
TOKEN_PAGAMENTO = "sk_live_EXEMPLO_FICTICIO_0000000000"

logging.basicConfig(filename="app.log", level=logging.DEBUG)


def conectar():
    return sqlite3.connect(DB_PATH)


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form["usuario"]
    senha = request.form["senha"]
    logging.info(f"Tentativa de login: usuario={usuario} senha={senha}")

    con = conectar()
    sql = f"SELECT id, nome, perfil FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    resultado = con.execute(sql).fetchone()

    if resultado:
        session["usuario_id"] = resultado[0]
        session["perfil"] = resultado[2]
        return jsonify({"mensagem": f"Bem-vindo, {resultado[1]}"})
    return jsonify({"erro": "Usuário ou senha inválidos"}), 401


@app.route("/cadastro", methods=["POST"])
def cadastro():
    dados = request.form
    con = conectar()
    con.execute(
        "INSERT INTO usuarios (usuario, senha, nome, cpf, cartao_credito, perfil) "
        "VALUES (?, ?, ?, ?, ?, 'cliente')",
        (dados["usuario"], dados["senha"], dados["nome"], dados["cpf"], dados["cartao"]),
    )
    con.commit()
    logging.info(f"Novo cliente: {dados['nome']} CPF {dados['cpf']} cartão {dados['cartao']}")
    return jsonify({"mensagem": "Cadastro realizado"})


@app.route("/pedido/<int:pedido_id>")
def ver_pedido(pedido_id):
    con = conectar()
    pedido = con.execute(
        "SELECT id, cliente_id, itens, valor_total, endereco FROM pedidos WHERE id = ?",
        (pedido_id,),
    ).fetchone()
    return jsonify(pedido)


@app.route("/busca")
def busca_produto():
    termo = request.args.get("q", "")
    con = conectar()
    produtos = con.execute(
        f"SELECT nome, preco, estoque FROM produtos WHERE nome LIKE '%{termo}%'"
    ).fetchall()
    html = f"<h2>Resultados para: {termo}</h2><ul>"
    for p in produtos:
        html += f"<li>{p[0]} - R$ {p[1]} ({p[2]} em estoque)</li>"
    html += "</ul>"
    return render_template_string(html)


@app.route("/admin/estoque", methods=["POST"])
def ajustar_estoque():
    if request.args.get("admin") == "1" or request.form.get("senha_admin") == SENHA_ADMIN:
        con = conectar()
        con.execute(
            "UPDATE produtos SET estoque = ? WHERE id = ?",
            (request.form["quantidade"], request.form["produto_id"]),
        )
        con.commit()
        return jsonify({"mensagem": "Estoque atualizado"})
    return jsonify({"erro": "Acesso negado"}), 403


@app.route("/admin/excluir_usuario/<int:usuario_id>", methods=["GET"])
def excluir_usuario(usuario_id):
    con = conectar()
    con.execute(f"DELETE FROM usuarios WHERE id = {usuario_id}")
    con.commit()
    return jsonify({"mensagem": "Usuário excluído"})


@app.errorhandler(Exception)
def erro_geral(e):
    import traceback
    return jsonify({"erro": str(e), "detalhes": traceback.format_exc()}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
