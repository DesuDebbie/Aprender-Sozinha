# =========================================
# AULA 4: Funções
# ========================================

# "def" define a função. Só corre quando a chamares.
# Os parênteses () podem ter parâmetros ou ficarem vazios.
# A indentação dentro da função é obrigatória.


# --- FUNÇÃO SEM PARÂMETROS ---
def saudacao():
    print("Bom dia, equipa!")


saudacao()   # chamas a função assim


# --- FUNÇÃO COM UM PARÂMETRO ---
def saudacao_personalizada(nome):
    print(f"Bom dia, {nome}!")


saudacao_personalizada("Inês")
saudacao_personalizada("Francisco")


# --- FUNÇÃO COM RETURN ---
# return devolve o valor para poderes guardar e usar depois
def calcular_bonus(salario, percentagem):
    bonus = salario * percentagem
    return bonus


bonus_ines = calcular_bonus(1500, 0.10)
bonus_francisco = calcular_bonus(2500, 0.05)
print(f"Bónus da Inês: {bonus_ines} euros")
print(f"Bónus do Francisco: {bonus_francisco} euros")


# --- FUNÇÃO COM LISTAS ---
# As funções trabalham bem com tudo o que já aprendeste!
def contar_ativos(lista_estados):
    total = 0
    for estado in lista_estados:
        if estado == "ativo":
            total += 1
    return total


estados = ["ativo", "inativo", "ativo", "ativo", "inativo"]
print(f"Funcionários ativos: {contar_ativos(estados)}")


# Exercicio 1
def apresentar_funcionario(nome, departamento):
    return f"Olá, {nome} do departamento {departamento}!"


apresentar_funcionario("Inês", "IT")
apresentar_funcionario("Francisco", "Marketing")
apresentar_funcionario("Ana", "Recursos Humanos")


# Exercicio 2
def info_produto(nome, preco, versao):
    return f"O produto {nome} custa {preco} euros e está na versão {versao}."


info_produto("Smartphone X", 999, "2.0")
info_produto("Laptop Pro", 1499, "3.5")
info_produto("Tablet S", 499, "1.2")


# Exercicio 3
def info_funcionario(nome, cargo, ano_de_entrada):
    print(f"{nome} é {cargo} e entrou na empresa em {ano_de_entrada}.")


info_funcionario("Inês", "Analista de Dados", 2020)
info_funcionario("Francisco", "Gestor de Projetos", 2018)
info_funcionario("Ana", "Especialista em Marketing", 2019)


# Exercicio 4
def calcular_salario_anual(salario_mensal):
    salario_anual = salario_mensal * 12
    return salario_anual


salario_ines = calcular_salario_anual(1500)
salario_francisco = calcular_salario_anual(2500)
salario_micael = calcular_salario_anual(2000)
print(f"Salário anual da Inês: {salario_ines} euros")
print(f"Salário anual do Francisco: {salario_francisco} euros")
print(f"Salário anual do Micael: {salario_micael} euros")


# Exercicio 5
def calcular_imposto(salario_anual, taxa_imposto):
    imposto = salario_anual * taxa_imposto
    return imposto


imposto_ines = calcular_imposto(salario_ines, 0.20)
imposto_francisco = calcular_imposto(salario_francisco, 0.25)
imposto_micael = calcular_imposto(salario_micael, 0.15)
print(f"Imposto anual da Inês: {imposto_ines} euros")
print(f"Imposto anual do Francisco: {imposto_francisco} euros")
print(f"Imposto anual do Micael: {imposto_micael} euros")


# Exercicio 6
def verificar_acesso(departamento):
    if departamento == "IT" or departamento == "Admin":
        return True
    else:
        return False


print(verificar_acesso("IT"))        # True
print(verificar_acesso("Admin"))     # True
print(verificar_acesso("Marketing"))  # False
print(verificar_acesso("Recursos Humanos"))  # False
