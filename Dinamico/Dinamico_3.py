# =============================================
# AULA: Pandas
# =============================================


# =============================================
# TEORIA
# =============================================

# O Pandas é uma biblioteca para trabalhar com dados em tabelas.
# Instalar: pip install pandas
# Importar: import pandas as pd


# --- DATAFRAME ---
# Um DataFrame é uma tabela com linhas e colunas.
# Crias a partir de um dicionário onde as chaves são as colunas.

# dados = {
#     "nome": ["Inês", "João"],
#     "salario": [1500, 2000]
# }
# df = pd.DataFrame(dados)


# --- VER INFORMAÇÃO ---
# df.head()        -> primeiras 5 linhas
# df.info()        -> tipos de dados e valores em falta
# df.describe()    -> estatísticas básicas das colunas numéricas


# --- SELECCIONAR COLUNAS ---
# df["nome"]               -> uma coluna
# df[["nome", "salario"]]  -> várias colunas


# --- FILTRAR LINHAS (como o WHERE do SQL) ---
# df[df["salario"] > 1500]                           -> salário maior que 1500
# df[df["departamento"] == "TI"]                     -> só o departamento TI
# df[(df["salario"] > 1500) & (df["ativo"] == True)] -> AND no Pandas usa &


# --- CÁLCULOS ---
# df["salario"].mean()  -> média
# df["salario"].max()   -> máximo
# df["salario"].min()   -> mínimo
# df["salario"].sum()   -> soma total


# --- FICHEIROS CSV ---
# df.to_csv("ficheiro.csv", index=False)  -> guardar (index=False não guarda o índice)
# df = pd.read_csv("ficheiro.csv")        -> ler


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

import pandas as pd

# --- EX 1 e 2: criar DataFrame, filtrar e calcular ---
produtos = {
    "nome": ["headset", "portatil", "rato", "teclado", "cadeira gaming"],
    "categoria": ["periferico", "eletronico", "periferico", "periferico", "mobiliario"],
    "preco": [100, 2000, 50, 100, 300],
    "stock": [60, 80, 20, 15, 90]   # valores maiores para o ex 3 fazer sentido
}

df = pd.DataFrame(produtos)
print(df)

# filtrar produtos com preço maior que 50
print(df[df["preco"] > 50])

# cálculos
print(f"Preço máximo: {df['preco'].max()}")
print(f"Preço mínimo: {df['preco'].min()}")
print(f"Preço médio: {df['preco'].mean()}")

# guardar CSV
df.to_csv("produtos.csv", index=False)
print("Ficheiro produtos.csv criado!")


# --- EX 3: ler CSV e filtrar por stock ---
df2 = pd.read_csv("produtos.csv")
print(df2)

df_stock = df2[df2["stock"] > 50]
print(df_stock)
df_stock.to_csv("produtos_stock.csv", index=False)
print("Ficheiro produtos_stock.csv criado!")
