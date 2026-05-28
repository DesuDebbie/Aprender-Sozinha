import pandas as pd
import matplotlib.pyplot as plt

df_vendas = pd.read_csv("vendas_empresa.csv")
print(df_vendas)

df_vendas["total_venda"] = df_vendas["quantidade"] * \
    df_vendas["preco_unitario"]
print("Total de vendas por produto:", df_vendas)

top_vendedores = df_vendas.groupby("vendedor")["total_venda"].sum()
top_vendedores = top_vendedores.sort_values(ascending=False)
print(top_vendedores.head(3))

total_vendas_por_categoria = df_vendas.groupby("categoria")[
    "total_venda"].sum()
print("Total de vendas por categoria:", total_vendas_por_categoria)
total_vendas_por_categoria.plot(
    kind="bar", title="Total de Vendas por Categoria", color=["blue", "orange"])
plt.xlabel("Categoria")
plt.ylabel("Total de Vendas")
plt.tight_layout()
plt.savefig("total_vendas_por_categoria.png")
print("Gráfico salvo")

df_vendas.to_csv("relatorio_final.csv", index=False)
print("Relatório final guardado!")


#########################

df_funcionarios = pd.read_csv("funcionarios_empresa.csv")
print(df_funcionarios)

salario_anual = df_funcionarios["salario"] * 12
df_funcionarios["salario_anual"] = salario_anual
print("Salário anual dos funcionários:", df_funcionarios)

top_departamentos = df_funcionarios.groupby("departamento")[
    "salario_anual"].mean()
top_departamentos = top_departamentos.sort_values(ascending=False)
print(top_departamentos.head(3))

salario_medio_por_departamento = df_funcionarios.groupby("departamento")[
    "salario_anual"].mean()
salario_medio_por_departamento.plot(
    kind="bar", title="Salário Médio por Departamento", color=["green", "red", "purple"])
plt.xlabel("Departamento")
plt.ylabel("Salário Médio Anual")
plt.tight_layout()
plt.savefig("salario_departamento.png")
print("Gráfico salvo")


df_funcionarios.to_csv("relatorio_rh.csv", index=False)
print("Relatório final guardado!")

#########################


df_stocks = pd.read_csv("stocks_loja.csv")
print(df_stocks)

valor_stock = df_stocks["stock_atual"] * df_stocks["preco_unitario"]
df_stocks["valor_stock"] = valor_stock
print("Valor total do stock por produto:", df_stocks)

valor_total_stock = df_stocks.groupby("categoria")["valor_stock"].sum()
valor_total_stock = valor_total_stock.sort_values(ascending=False)
print(valor_total_stock.head(3))

df_stocks["stock_critico"] = df_stocks["stock_atual"] < df_stocks["stock_minimo"]
print(df_stocks[df_stocks["stock_critico"] == True])

valor_total_stock.plot(
    kind="bar", title="Valor Total do Stock por Categoria", color=["cyan", "magenta"])
plt.xlabel("Categoria")
plt.ylabel("Valor Total do Stock")
plt.tight_layout()
plt.savefig("stock_categoria.png")
print("Gráfico salvo")

df_stocks.to_csv("relatorio_stock.csv", index=False)
print("Relatório final guardado!")


#######################

df_presencas = pd.read_csv("presencas.csv")
print(df_presencas)

percentagem_presenca = dias_trabalhados/dia_uteis * 100
df_presencas["percentagem_presenca"] = percentagem_presenca
print(df_presencas)
