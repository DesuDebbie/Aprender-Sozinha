# =============================================
# AULA 3 SQL: INSERT, UPDATE e DELETE
# =============================================


# =============================================
# TEORIA
# =============================================

# --- INSERT ---
# Adiciona um novo registo à tabela.
# Especifica sempre as colunas para maior clareza.
# Os valores de texto precisam sempre de aspas simples!

# INSERT INTO produtos (nome, preco, stock) VALUES ('Teclado', 29.99, 100)


# --- UPDATE ---
# Edita um registo que já existe.
# O WHERE é OBRIGATÓRIO! Sem ele actualiza todos os registos!

# UPDATE produtos SET preco = 39.99 WHERE id = 1
# UPDATE produtos SET preco = 39.99, stock = 200 WHERE id = 1


# --- DELETE ---
# Apaga um registo.
# O WHERE é OBRIGATÓRIO! Sem ele apaga todos os registos!

# DELETE FROM produtos WHERE id = 1


# --- ATENÇÃO ---
# Texto em SQL precisa sempre de aspas simples: 'Headphones'
# Sem aspas o SQL pensa que é um nome de coluna e dá erro!
# Depois de INSERT, UPDATE e DELETE faz sempre conn.commit()!


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

import sqlite3

conn = sqlite3.connect("loja.db")
cursor = conn.cursor()

# --- EX 1: inserir produtos ---
cursor.execute(
    "INSERT INTO produtos (nome, preco, stock) VALUES ('Headphones', 100.0, 50)")
cursor.execute(
    "INSERT INTO produtos (nome, preco, stock) VALUES ('Mouse', 50.0, 100)")
conn.commit()
print("Produtos inseridos com sucesso!")

# --- EX 2: actualizar preços ---
cursor.execute("UPDATE produtos SET preco = 120.0 WHERE nome = 'Headphones'")
cursor.execute("UPDATE produtos SET preco = 60.0 WHERE nome = 'Mouse'")
conn.commit()
print("Produtos actualizados com sucesso!")

# --- EX 3: apagar produto e confirmar ---
cursor.execute("DELETE FROM produtos WHERE nome = 'Headphones'")
conn.commit()
print("Produto apagado com sucesso!")

cursor.execute("SELECT * FROM produtos")
for linha in cursor.fetchall():
    print(linha)

conn.close()
