horas_trabalhadas = 10
salario = 1500
anos_empresa = 3
nome_utilizador = "Debora"
palavra_passe = "abc123"


if horas_trabalhadas > 8:
    print("Há horas extras!")
elif horas_trabalhadas == 8:
    print(" Foi um dia normal de trabalho.")
else:
    print("Falta de horas trabalhadas.")


if anos_empresa >= 5:
    print("Recebe 10% de aumento!")
elif anos_empresa <= 2:
    print("Recebe 5% de aumento!")
else:
    print("Não recebe aumento.")

if anos_empresa >= 5:
    bonus = salario * 0.10
elif anos_empresa <= 2:
    bonus = salario * 0.05
else:
    bonus = 0
print(f"O bônus é: {bonus:.2f}")


if nome_utilizador == "Debora" and palavra_passe == True:
    print("Login bem-sucedido!")
else:
    print("Credenciais inválidas. Tente novamente.")


# =============================================
# AULA 2: Condições (if / elif / else)
# =============================================

# --- EXEMPLO 1: horas trabalhadas ---
horas_trabalhadas = 10

if horas_trabalhadas > 8:
    print("Há horas extra!")
elif horas_trabalhadas == 8:   # exactamente 8
    print("Foi um dia normal.")
else:                           # menos de 8
    print("Faltam horas.")


# --- EXEMPLO 2: bónus ---
# O elif já sabe que anos < 5, não precisas de repetir
salario = 1500
anos_empresa = 3

if anos_empresa >= 5:
    bonus = salario * 0.10
elif anos_empresa >= 2:
    bonus = salario * 0.05
else:
    bonus = 0

print(f"Valor do bónus: {bonus} euros")


# --- EXEMPLO 3: login ---
# palavra_passe deve ser str, não bool!
nome_utilizador = "Debora"
palavra_passe = "abc123"

if nome_utilizador == "Debora" and palavra_passe == "abc123":
    print("Login bem-sucedido!")
else:
    print("Credenciais inválidas. Tente novamente.")