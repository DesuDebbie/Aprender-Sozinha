nome = "Inês"
idade = 29

print(nome)
print(f"Chamo-me {nome} e tenho {idade} anos!")


nome_do_produto = "Iphone 14 Pro Max"
versão = "15.5.4"
numero_de_utilizadores_ativos = 100
produção = True

print(f"O {nome_do_produto} tem a versão {versão} e tem {numero_de_utilizadores_ativos} utilizadores ativos. Está em produção? {produção}")
print(nome_do_produto, versão, numero_de_utilizadores_ativos, produção)

preço_mensal = 10.99
preço_anual = preço_mensal * 12

print(preço_anual)


# =============================================
# AULA 1: Variáveis e Tipos de Dados
# =============================================

# str (texto) - sempre entre aspas
nome_funcionario = "Inês Silva"
departamento = "Tecnologia"

# int (número inteiro, sem vírgula)
idade = 28
numero_projetos = 5

# float (decimal - usa ponto, não vírgula!)
salario = 1850.50

# bool (só pode ser True ou False)
esta_ativo = True
tem_acesso_admin = False

# mostrar no ecrã
print(nome_funcionario)

# f-string: f antes das aspas, variável dentro de {}
print(f"Funcionário: {nome_funcionario}")
print(f"Salário anual: {salario * 12} euros")

# verificar o tipo de uma variável
print(type(nome_funcionario))  # str
print(type(salario))           # float
print(type(esta_ativo))        # bool

# variáveis são independentes!
# se mudares o preco_mensal depois, o anual não actualiza
preco_mensal = 10.99
preco_anual = preco_mensal * 12
print(f"Mensal: {preco_mensal} | Anual: {preco_anual}")

preco_mensal = 15.99          # mudei o mensal
print(preco_anual)             # anual continua 131.88!
preco_anual = preco_mensal * 12  # tens de recalcular
print(preco_anual)             # agora sim: 191.88
