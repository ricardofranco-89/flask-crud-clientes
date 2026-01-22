import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for
from database import criar_tabela, conectar



load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

criar_tabela()



@app.route('/')
def home():
    return render_template('index.html')




@app.route('/cadastrar', methods = ['POST'])
def cadastrar():
    nome = request.form['nome']
    email = request.form['email']

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        'INSERT INTO clientes (nome, email) VALUES (?, ?)',
        (nome, email)
    )

    conn.commit()
    conn.close()

    return  redirect(url_for('listar_clientes'))




@app.route('/clientes')
def listar_clientes():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM clientes')
    clientes = cursor.fetchall()

    conn.close()

    return render_template('clientes.html', clientes=clientes)




@app.route('/deletar/<int:cliente_id>')
def deletar_cliente(cliente_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        'DELETE FROM clientes WHERE id = ?',
        (cliente_id,)
    )

    conn.commit()
    conn.close()

    return  redirect(url_for('listar_clientes'))




@app.route('/editar/<int:cliente_id>')
def editar_cliente(cliente_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        'SELECT * FROM clientes WHERE id = ?',
        (cliente_id,)
    )

    cliente = cursor.fetchone()
    conn.close()

    return  render_template('editar.html', cliente = cliente)




@app.route('/atualizar/<int:cliente_id>', methods = ['POST'])
def atualizar_cliente(cliente_id):
    nome = request.form['nome']
    email = request.form['email']

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        'UPDATE clientes SET nome = ?, email = ? WHERE id = ?',
        (nome, email, cliente_id)
    )

    conn.commit()
    conn.close()

    return  redirect(url_for('listar_clientes'))




if __name__ == '__main__':
    app.run(debug=True)




