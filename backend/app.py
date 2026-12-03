import os
from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

def conectar():
    return mysql.connector.connect(host="localhost", user="root",
        password=os.environ.get("DB_PASSWORD", "sua_senha"), database="livraria")

@app.route('/livros', methods=['GET'])
def listar_livros():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM livros")
    dados = cursor.fetchall()
    conn.close()
    return jsonify(dados)

@app.route('/livros/<int:id>', methods=['GET'])
def buscar_livro(id):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM livros WHERE id=%s", (id,))
    dados = cursor.fetchone()
    conn.close()
    if not dados:
        return jsonify({"erro": "Livro não encontrado"}), 404
    return jsonify(dados)

@app.route('/livros', methods=['POST'])
def criar_livro():
    d = request.json
    conn = conectar(); cursor = conn.cursor()
    cursor.execute("INSERT INTO livros (titulo, autor, preco_custo, preco_venda, estoque) VALUES (%s,%s,%s,%s,%s)",
                   (d['titulo'], d['autor'], d['preco_custo'], d['preco_venda'], d['estoque']))
    conn.commit(); conn.close()
    return jsonify({"msg": "Livro cadastrado!"}), 201

@app.route('/livros/<int:id>', methods=['PUT'])
def atualizar_livro(id):
    d = request.json
    conn = conectar(); cursor = conn.cursor()
    cursor.execute("UPDATE livros SET titulo=%s, autor=%s, preco_custo=%s, preco_venda=%s, estoque=%s WHERE id=%s",
                   (d['titulo'], d['autor'], d['preco_custo'], d['preco_venda'], d['estoque'], id))
    conn.commit(); conn.close()
    return jsonify({"msg": "Atualizado!"})

@app.route('/livros/<int:id>', methods=['DELETE'])
def excluir_livro(id):
    conn = conectar(); cursor = conn.cursor()
    cursor.execute("DELETE FROM livros WHERE id=%s", (id,))
    conn.commit(); conn.close()
    return jsonify({"msg": "Excluído!"})

if __name__ == '__main__':
    app.run(debug=True)
