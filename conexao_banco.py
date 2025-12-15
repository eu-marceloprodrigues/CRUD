import mysql.connector
from mysql.connector import Error
import hashlib

def conectar():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='123456789*',
        database='bdlogin'
    )

def hash_senha(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

def criar_senha(log, key):
    try:
        senha_hash = hash_senha(key)

        with conectar() as conexao:
            cursor = conexao.cursor()
            comando = 'INSERT INTO tblog (idlog, senha) VALUES (%s, %s)'
            cursor.execute(comando, (log, key))
            conexao.commit()

        print("✅ Usuário cadastrado com sucesso!")
        conexao.close()
        cursor.close()

    except Error as e:
        print("❌ Erro ao cadastrar usuário:", e)

def ler_dados():
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            cursor.execute('SELECT idlog, senha FROM tblog')
            resultado = cursor.fetchall()

        if not resultado:
            print("⚠ Nenhum usuário cadastrado.")
            return

        print("\nUsuários cadastrados:")
        for usuario in resultado:
            print(f"Nome: {usuario[0]} | Senha: {usuario[1]}")
            conexao.close()
            cursor.close()

    except Error as e:
        print("❌ Erro ao ler dados:", e)

def alterar_dados(log, key):
    try:
        senha_hash = hash_senha(key)

        with conectar() as conexao:
            cursor = conexao.cursor()
            comando = 'UPDATE tblog SET senha = %s WHERE idlog = %s'
            cursor.execute(comando, (key, log))
            conexao.commit()

        if cursor.rowcount == 0:
            print("❌ Usuário não encontrado.")
        else:
            print("✅ Senha alterada com sucesso!")

            conexao.close()
            cursor.close()

    except Error as e:
        print("❌ Erro ao alterar senha:", e)

def deletar_dados(log):
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            comando = "DELETE FROM tblog WHERE idlog = %s"
            cursor.execute(comando, (log,))
            conexao.commit()

        if cursor.rowcount == 0:
            print("❌ Usuário não encontrado.")
        else:
            print("✅ Usuário deletado com sucesso!")
            conexao.close()
            cursor.close()

    except Error as e:
        print("❌ Erro ao deletar usuário:", e)
