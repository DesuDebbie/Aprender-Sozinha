# =============================================
# AULA 2 SQL: SELECT e WHERE
# =============================================


# =============================================
# TEORIA
# =============================================

# --- SELECT ---
# Serve para buscar dados de uma tabela.
# SELECT * -> devolve todas as colunas
# SELECT nome, preco -> devolve só as colunas especificadas

# SELECT * FROM produtos
# SELECT nome, preco FROM produtos


# --- WHERE ---
# Serve para filtrar resultados, como o if em Python.

# SELECT * FROM produtos WHERE preco > 50
# SELECT * FROM clientes WHERE ativo = 1


# --- OPERADORES ---
# =   igual a
# !=  diferente de
# >   maior que
# <   menor que
# >=  maior ou igual
# <=  menor ou igual


# --- AND e OR ---
# AND -> as duas condições têm de ser verdadeiras
# OR  -> basta uma das condições ser verdadeira

# SELECT * FROM produtos WHERE preco > 20 AND stock > 50
# SELECT * FROM funcionarios WHERE departamento = 'TI' OR departamento = 'Admin'


# --- ORDER BY ---
# Ordena os resultados.
# ASC  -> ordem crescente (do menor para o maior)
# DESC -> ordem decrescente (do maior para o menor)

# SELECT * FROM produtos ORDER BY preco ASC
# SELECT * FROM produtos ORDER BY preco DESC


# --- LIMIT ---
# Limita o número de resultados devolvidos.

# SELECT * FROM produtos LIMIT 3


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

import sqlite3

conn = sqlite3.connect("loja.db")
cursor = conn.cursor()

# --- EX 1: SELECT de colunas específicas ---
print("\n--- Só nome e preço ---")
cursor.execute("SELECT nome, preco FROM produtos")
for linha in cursor.fetchall():
    print(f"Produto: {linha[0]} custa {linha[1]} euros")

# --- EX 2: WHERE para filtrar ---
print("\n--- Produtos com stock superior a 50 ---")
cursor.execute("SELECT nome, stock FROM produtos WHERE stock > 50")
for linha in cursor.fetchall():
    print(f"Produto: {linha[0]} tem {linha[1]} unidades em stock")

# --- EX 3: ORDER BY e LIMIT ---
print("\n--- Produtos do mais barato ao mais caro ---")
cursor.execute("SELECT * FROM produtos ORDER BY preco ASC")
for linha in cursor.fetchall():
    print(linha)

print("\n--- Os 2 produtos mais caros ---")
cursor.execute("SELECT * FROM produtos ORDER BY preco DESC LIMIT 2")
for linha in cursor.fetchall():
    print(linha)

conn.close()
