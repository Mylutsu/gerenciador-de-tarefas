import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_PATH = os.path.join(BASE_DIR, "tarefas.db")

def conectar():
    return sqlite3.connect(DB_PATH)

def criar_tabela():
    
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            concluida INTEGER DEFAULT 0
        )
    """)

    conexao.commit()
    conexao.close()

def adicionar_tarefa(titulo):
    conexao = conectar()    #chama a função "conectar()" para estabelecer uma conexão com o banco de dados
    cursor = conexao.cursor() #envia comandos SQL para o banco de dados
    #conexão = telefone /// cursor = pessoa falando

    #INSERT
    cursor.execute(
        "INSERT INTO tarefas (titulo) VALUES (?)", #INSERT INTO = inserir dados /// tarefas = tabela /// titulo = coluna /// VALUES (?) = valor a ser inserido
        (titulo,) #tupla com 1 elemento, SQLite vai substituir o ? por esse valor /// sem virgula, não é tupla
    )

    conexao.commit() #confirma a operação
    conexao.close() #fecha a conexão com o banco de dados

    
def listar_tarefas():
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("SELECT id, titulo, concluida FROM tarefas")
        tarefas = cursor.fetchall() #fetchall() retorna todas as linhas, cada linha vira uma tupla, dando como no final uma lista de tuplas

        conexao.close()
        return tarefas

def concluir_tarefa(id_tarefa):
    #abrir conexão com o banco
    conexao = conectar()
    cursor = conexao.cursor()

    #SQL para marcar a tarefa como concluida
    cursor.execute(
        "UPDATE tarefas SET concluida = 1 WHERE id = ?",
        (id_tarefa,)
    )

    #confirma alteração no banco
    conexao.commit()

    #fecha a conexão
    conexao.close()


def excluir_tarefa(id_tarefa):
    #abrir conexão com o banco
    conexao = conectar()
    cursor = conexao.cursor()

    #SQL para excluir a tarefa
    cursor.execute(
        "DELETE FROM tarefas WHERE id = ?",
        (id_tarefa,)
    )

    #confirma alteração no banco
    conexao.commit()

    #fecha a conexão
    conexao.close()

def tarefa_existe(id_tarefa):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT id FROM tarefas WHERE id = ?",
        (id_tarefa,)
    )

    #retorna uma linha ou None // usado para veruficar existencia
    resultado = cursor.fetchone()
    conexao.close()

    #retorna True se existir uma tarefa, False caso não exista
    return resultado is not None
