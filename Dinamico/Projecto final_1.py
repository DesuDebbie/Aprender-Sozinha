# =============================================
# PROJECTO FINAL: SISTEMA COMPLETO DE VENDAS
# =============================================


# =============================================
# PORQUÊ CADA ESCOLHA
# =============================================

# --- PORQUÊ sqlite3 + pandas + csv ---
# sqlite3 -> para guardar os dados de forma permanente numa base de dados
# pandas  -> para analisar e exportar os dados facilmente
# csv     -> para escrever o relatório com cabeçalhos organizados


# --- PORQUÊ AUTOINCREMENT nas vendas mas não nos produtos ---
# Nos produtos metemos o id manualmente (1, 2, 3...) porque sabemos
# exactamente quais são os produtos.
# Nas vendas usamos AUTOINCREMENT porque as vendas são geradas
# automaticamente pelo sistema e não queremos gerir os ids manualmente.


# --- PORQUÊ FUNÇÕES PARA CADA OPÇÃO DO MENU ---
# Cada opção do menu tem a sua própria função porque:
# 1. O código fica mais organizado e fácil de ler
# 2. Se precisares de corrigir algo, sabes exactamente onde ir
# 3. Podes reutilizar a função noutros sítios se precisares


# --- PORQUÊ while True COM break ---
# O while True cria um loop infinito que mantém o menu sempre activo.
# O break só acontece quando o utilizador escolhe sair.
# Sem o while True o menu aparecia só uma vez e o programa terminava.


# --- PORQUÊ JOIN na exportação ---
# A tabela vendas só tem o produto_id, não o nome do produto.
# O JOIN liga as duas tabelas para poderes mostrar o nome
# em vez do id, que é muito mais útil num relatório.


# --- PORQUÊ pd.read_csv no final ---
# Depois de exportar o relatório, lemos o CSV com Pandas
# para podermos fazer análise, como calcular o total de unidades vendidas.
# O Pandas é muito mais poderoso para análise do que o csv simples.


# =============================================
# CÓDIGO COMPLETO E CORRIGIDO
# =============================================

import sqlite3
import pandas as pd
import csv

conn = sqlite3.connect("venda.db")
cursor = conn.cursor()

# --- CRIAR TABELAS ---
cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY,
        nome TEXT NOT NULL,
        categoria TEXT NOT NULL,
        preco REAL NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        produto_id INTEGER,
        quantidade INTEGER,
        data TEXT NOT NULL
    )
""")
conn.commit()

# --- INSERIR PRODUTOS ---
# id manual porque sabemos exactamente quais são os produtos
cursor.execute(
    "INSERT INTO produtos VALUES (1, 'Teclado', 'Eletronico', 29.99)")
cursor.execute("INSERT INTO produtos VALUES (2, 'Rato', 'Periferico', 19.99)")
cursor.execute(
    "INSERT INTO produtos VALUES (3, 'Monitor', 'Eletronico', 199.99)")
cursor.execute(
    "INSERT INTO produtos VALUES (4, 'Gaming Chair', 'Mobiliario', 99.99)")
cursor.execute(
    "INSERT INTO produtos VALUES (5, 'Router', 'Periferico', 59.99)")
conn.commit()

# --- INSERIR VENDAS ---
# sem id porque AUTOINCREMENT trata disso
cursor.execute(
    "INSERT INTO vendas (produto_id, quantidade, data) VALUES (1, 2, '2022-01-01')")
cursor.execute(
    "INSERT INTO vendas (produto_id, quantidade, data) VALUES (2, 3, '2022-01-02')")
cursor.execute(
    "INSERT INTO vendas (produto_id, quantidade, data) VALUES (3, 1, '2022-01-03')")
cursor.execute(
    "INSERT INTO vendas (produto_id, quantidade, data) VALUES (4, 2, '2022-01-04')")
cursor.execute(
    "INSERT INTO vendas (produto_id, quantidade, data) VALUES (5, 1, '2022-01-05')")
cursor.execute(
    "INSERT INTO vendas (produto_id, quantidade, data) VALUES (1, 1, '2022-01-06')")
conn.commit()


# --- FUNÇÕES ---

def ver_todos_os_produtos():
    # SELECT simples para mostrar todos os produtos
    cursor.execute("SELECT * FROM produtos")
    for linha in cursor.fetchall():
        print(linha)


def adicionar_um_produto_novo():
    # input() para pedir os dados ao utilizador
    # float() para converter o preço de texto para decimal
    nome = input("Nome do produto: ")
    categoria = input("Categoria do produto: ")
    preco = float(input("Preço do produto: "))
    cursor.execute(
        "INSERT INTO produtos VALUES (NULL, ?, ?, ?)",
        (nome, categoria, preco))
    conn.commit()
    print("Produto adicionado com sucesso!")


def ver_todas_as_vendas():
    cursor.execute("SELECT * FROM vendas")
    for linha in cursor.fetchall():
        print(linha)


def ver_vendas_por_produto():
    # parâmetro dinâmico: o utilizador escolhe o id
    produto_id = int(input("ID do produto: "))
    cursor.execute("SELECT * FROM vendas WHERE produto_id = ?", (produto_id,))
    for linha in cursor.fetchall():
        print(linha)


def exportar_relatorio_de_vendas_para_csv():
    # JOIN para ligar vendas com produtos e mostrar o nome
    cursor.execute("""
        SELECT produtos.nome, vendas.quantidade
        FROM vendas
        JOIN produtos ON vendas.produto_id = produtos.id
    """)
    with open("relatorio_vendas.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Produto", "Quantidade"])
        for linha in cursor.fetchall():
            writer.writerow(linha)
    print("Relatório exportado com sucesso!")


# --- MENU ---
# while True mantém o menu activo até o utilizador sair
while True:
    print("\n--- Menu ---")
    print("1- Ver todos os produtos")
    print("2- Adicionar um produto novo")
    print("3- Ver todas as vendas")
    print("4- Ver vendas por produto")
    print("5- Exportar relatório de vendas para CSV")
    print("0- Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        ver_todos_os_produtos()
    elif opcao == "2":
        adicionar_um_produto_novo()
    elif opcao == "3":
        ver_todas_as_vendas()
    elif opcao == "4":
        ver_vendas_por_produto()
    elif opcao == "5":
        exportar_relatorio_de_vendas_para_csv()
    elif opcao == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida. Tente novamente.")


# --- ANÁLISE COM PANDAS ---
# lemos o CSV que criámos e fazemos análise
df = pd.read_csv("relatorio_vendas.csv")
print(df)
print(f"Total de unidades vendidas: {df['Quantidade'].sum()}")

conn.close()
