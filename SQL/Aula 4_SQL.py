# =============================================
# AULA 4 SQL: JOIN
# =============================================


# =============================================
# TEORIA
# =============================================

# --- O QUE É UM JOIN ---
# Serve para juntar duas tabelas numa só consulta.
# Usa-se quando a informação está dividida em tabelas diferentes
# que se relacionam entre si.


# --- CHAVE ESTRANGEIRA ---
# É o id de um registo de outra tabela.
# Por exemplo, na tabela encomendas o cliente_id é o id do cliente
# na tabela clientes. É o que liga as duas tabelas.


# --- ESTRUTURA DO JOIN ---
# SELECT tabela1.coluna, tabela2.coluna
# FROM tabela1
# JOIN tabela2 ON tabela1.chave_estrangeira = tabela2.id

# Exemplo:
# SELECT clientes.nome, encomendas.produto
# FROM encomendas
# JOIN clientes ON encomendas.cliente_id = clientes.id


# --- JOIN COM WHERE ---
# O WHERE vem sempre DEPOIS do JOIN, nunca dentro do SELECT!

# SELECT produtos.nome, vendas.quantidade
# FROM vendas
# JOIN produtos ON vendas.produto_id = produtos.id
# WHERE vendas.quantidade > 1


# --- ALIASES ---
# Podes usar letras para abreviar os nomes das tabelas.

# SELECT c.nome, e.produto
# FROM encomendas e
# JOIN clientes c ON e.cliente_id = c.id


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

import sqlite3

conn = sqlite3.connect("loja.db")
cursor = conn.cursor()

# --- EX 1: criar tabela vendas e fazer JOIN ---
cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        produto_id INTEGER,
        quantidade INTEGER
    )
""")

cursor.execute("INSERT INTO vendas (produto_id, quantidade) VALUES (1, 2)")
cursor.execute("INSERT INTO vendas (produto_id, quantidade) VALUES (2, 3)")
cursor.execute("INSERT INTO vendas (produto_id, quantidade) VALUES (3, 1)")
conn.commit()

cursor.execute("""
    SELECT produtos.nome, vendas.quantidade
    FROM vendas
    JOIN produtos ON vendas.produto_id = produtos.id
""")

for linha in cursor.fetchall():
    print(f"Produto: {linha[0]}, Quantidade: {linha[1]}")


# --- EX 2: JOIN com WHERE ---
cursor.execute("""
    SELECT produtos.nome, vendas.quantidade
    FROM vendas
    JOIN produtos ON vendas.produto_id = produtos.id
    WHERE vendas.quantidade > 1
""")

for linha in cursor.fetchall():
    print(f"Produto: {linha[0]}, Quantidade: {linha[1]}")


# --- EX 3: JOIN entre encomendas e clientes com WHERE ---
cursor.execute("""
    SELECT clientes.nome, encomendas.produto, encomendas.total
    FROM encomendas
    JOIN clientes ON encomendas.cliente_id = clientes.id
    WHERE clientes.id = 1
""")

for linha in cursor.fetchall():
    print(f"Cliente: {linha[0]}, Produto: {linha[1]}, Total: {linha[2]}")

conn.close()
