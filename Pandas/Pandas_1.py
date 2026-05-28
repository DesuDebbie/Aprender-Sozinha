# =============================================
# PANDAS AVANÇADO
# =============================================


# =============================================
# TEORIA
# =============================================

# --- GROUPBY ---
# Agrupa dados por uma categoria e faz cálculos em cada grupo.
# É como o GROUP BY do SQL.

# df.groupby("departamento")["salario"].mean()  -> média por grupo
# df.groupby("departamento")["vendas"].sum()    -> soma por grupo
# df.groupby("departamento")["salario"].max()   -> máximo por grupo


# --- ORDENAR DADOS ---
# sort_values() ordena o DataFrame por uma coluna.
# ascending=False -> ordem decrescente (maior para menor)
# ascending=True  -> ordem crescente (menor para maior)

# df.sort_values("salario", ascending=False)


# --- HEAD E TAIL ---
# df.head(3)  -> primeiras 3 linhas
# df.tail(3)  -> últimas 3 linhas


# --- VALORES EM FALTA ---
# None ou NaN significa valor em falta.
# df.isnull()     -> mostra onde há valores em falta
# df.dropna()     -> remove linhas com valores em falta
# df.fillna(0)    -> substitui valores em falta por 0


# --- GRÁFICOS ---
# O Pandas tem gráficos integrados que usam o matplotlib.
# Instalar: pip install matplotlib
# Importar: import matplotlib.pyplot as plt

# Tipos de gráficos:
# kind="bar"   -> barras verticais
# kind="barh"  -> barras horizontais
# kind="line"  -> linhas
# kind="pie"   -> circular

# plt.show()              -> mostrar o gráfico no ecrã
# plt.savefig("fig.png")  -> guardar o gráfico num ficheiro
# plt.xlabel("texto")     -> legenda do eixo X
# plt.ylabel("texto")     -> legenda do eixo Y
# plt.tight_layout()      -> ajusta o espaçamento automaticamente


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

import pandas as pd
import matplotlib.pyplot as plt

vendedores = {
    "nome": ["Inês", "João", "Maria", "Carlos", "Sofia", "Francisco"],
    "regiao": ["Norte", "Sul", "Sul", "Norte", "Norte", "Sul"],
    "vendas": [1000, 1500, 1200, 800, 1300, 1100],
    "salario": [1000, 1500, 1200, 800, 1300, 1100],
}

df = pd.DataFrame(vendedores)
print(df)

# --- EX 1: groupby por região ---
total_vendas = df.groupby("regiao")["vendas"].sum()
print("Total de vendas por região:", total_vendas)

media_salario = df.groupby("regiao")["salario"].mean()
print("Média de salário por região:", media_salario)


# --- EX 2: ordenar e top 3 ---
df_vendas = df.sort_values(by="vendas", ascending=False)
print("Top 3 vendedores:")
print(df_vendas.head(3))


# --- EX 3: gráfico guardado em ficheiro ---
total_vendas.plot(kind="bar", title="Total de vendas por região", color=[
                  "blue", "orange"])
plt.xlabel("Região")
plt.ylabel("Total de vendas")
plt.tight_layout()
plt.savefig("vendas_regiao.png")  # guarda em vez de mostrar
print("Gráfico guardado!")
