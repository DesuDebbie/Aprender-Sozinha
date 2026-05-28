# =============================================
# AULA 1 SQL: Bases de dados com SQLite
# =============================================


# =============================================
# TEORIA
# =============================================

# Uma base de dados guarda informação em tabelas, como um Excel mais poderoso.
# Cada tabela tem colunas (categorias) e linhas (registos).
# O SQLite guarda a base de dados num ficheiro .db na tua pasta.


# --- CRUD: os 4 comandos base ---
# INSERT -> adiciona dados
# SELECT -> lê dados
# UPDATE -> edita dados
# DELETE -> apaga dados


# --- TIPOS DE DADOS EM SQL ---
# TEXT    -> texto
# INTEGER -> número inteiro
# REAL    -> número decimal
# BOOLEAN -> verdadeiro/falso (guarda 0 ou 1)


# --- LIGAR À BASE DE DADOS ---
# sqlite3.connect() -> cria ou abre a base de dados
# conn.cursor()     -> cria o cursor para enviar comandos SQL
# conn.commit()     -> guarda as alterações (obrigatório após INSERT/UPDATE/DELETE)
# conn.close()      -> fecha a ligação (sempre no fim)


# --- CRIAR TABELA ---
# CREATE TABLE IF NOT EXISTS -> cria só se não existir
# PRIMARY KEY AUTOINCREMENT  -> gera o id automaticamente
# NOT NULL                   -> campo obrigatório


# --- INSERIR E LER DADOS ---
# Com AUTOINCREMENT especificas as colunas sem o id
# fetchall() vai buscar todos os resultados do SELECT
# Cada linha é uma tupla, acedes pelos índices: linha[0], linha[1], etc.

# converter boolean:
# O SQLite guarda booleans como 0 e 1
# Usa bool(linha[3]) para converter para True/False


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

import sqlite3

conn = sqlite3.connect("loja.db")
cursor = conn.cursor()

# --- EX 1 e 2: tabela produtos ---
cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL NOT NULL,
        stock INTEGER NOT NULL
    )
""")

cursor.execute(
    "INSERT INTO produtos (nome, preco, stock) VALUES ('Teclado', 29.99, 100)")
cursor.execute(
    "INSERT INTO produtos (nome, preco, stock) VALUES ('Rato', 19.99, 150)")
cursor.execute(
    "INSERT INTO produtos (nome, preco, stock) VALUES ('Monitor', 199.99, 50)")
cursor.execute(
    "INSERT INTO produtos (nome, preco, stock) VALUES ('Impressora', 89.99, 30)")
conn.commit()

cursor.execute("SELECT * FROM produtos")
resultados = cursor.fetchall()

for linha in resultados:
    print(
        f"ID: {linha[0]} | Nome: {linha[1]} | Preço: {linha[2]} | Stock: {linha[3]}")


# --- EX 3: tabela clientes ---
cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL,
        ativo BOOLEAN NOT NULL
    )
""")

cursor.execute(
    "INSERT INTO clientes (nome, email, ativo) VALUES ('Alice', 'alice@example.com', 1)")
cursor.execute(
    "INSERT INTO clientes (nome, email, ativo) VALUES ('Bob', 'bob@example.com', 1)")
cursor.execute(
    "INSERT INTO clientes (nome, email, ativo) VALUES ('Charlie', 'charlie@example.com', 0)")
conn.commit()

cursor.execute("SELECT * FROM clientes")
resultados = cursor.fetchall()

for linha in resultados:
    print(
        f"ID: {linha[0]} | Nome: {linha[1]} | Email: {linha[2]} | Ativo: {bool(linha[3])}")

conn.close()
