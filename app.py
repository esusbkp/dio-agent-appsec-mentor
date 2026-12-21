from flask import Flask, request, jsonify
import sqlite3
import hashlib

app = Flask(__name__)

# Função para inicializar o banco de dados (exemplo)
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password_hash TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"erro": "Dados JSON inválidos"}), 400
        
        usuario = data.get('usuario')
        senha = data.get('senha')
        
        # Validação básica de entrada
        if not usuario or not senha:
            return jsonify({"erro": "Usuário e senha são obrigatórios"}), 400
        
        # Hash da senha para comparação segura
        senha_hash = hashlib.sha256(senha.encode()).hexdigest()
        
        # ✅ CORREÇÃO: Usar queries parametrizadas com placeholders (?)
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        
        # Query parametrizada - previne SQL Injection
        query = "SELECT * FROM users WHERE username = ? AND password_hash = ?"
        cursor.execute(query, (usuario, senha_hash))
        
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return jsonify({"mensagem": "Login bem-sucedido", "usuario": usuario})
        else:
            return jsonify({"mensagem": "Credenciais inválidas"}), 401
            
    except Exception as e:
        return jsonify({"erro": "Erro interno do servidor"}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=False)  # ⚠️ Nunca use debug=True em produção