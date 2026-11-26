import mysql.connector
import pandas as pd

#construir a conexao com o server MySQL
def conectar():
    conexao = mysql.connector.connect(
        host='localhost', #onde esta o mysql
        user='Vendas',#usuario do mysql
        password='App@Vendas2026',#senha do mysql
        database='cadastro_clientes'#nome da base de dados
    )
    return conexao
def cadastrar(nome, cpf, telefone):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO clientes (nome, cpf, telefone) VALUES (%s, %s, %s)",
            (nome, cpf, telefone)
        )
        conexao.commit()
    finally:
        if "cursor" in locals():
            cursor.close()
        conexao.close()
    