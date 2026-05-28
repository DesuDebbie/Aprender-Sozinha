# =============================================
# TRATAMENTO DE ERROS
# =============================================


# =============================================
# TEORIA
# =============================================

# --- O QUE SÃO ERROS ---
# Quando algo corre mal o Python lança um erro e o programa pára.
# O try/except apanha esse erro e trata dele sem o programa parar.


# --- ERROS MAIS COMUNS ---
# ValueError        -> converter texto para número quando não é possível
# FileNotFoundError -> abrir um ficheiro que não existe
# ZeroDivisionError -> dividir por zero
# IndexError        -> aceder a um índice que não existe numa lista
# KeyError          -> aceder a uma chave que não existe num dicionário


# --- ESTRUTURA COMPLETA ---
# try     -> código que pode dar erro
# except  -> o que fazer se der erro
# else    -> corre só se NÃO houver erro
# finally -> corre sempre, haja erro ou não

# try:
#     numero = int(input("Escreve um número: "))
# except ValueError:
#     print("Isso não é um número!")
# else:
#     print(f"Número válido: {numero}")
# finally:
#     print("Operação terminada.")


# --- VÁRIOS EXCEPT ---
# Podes ter vários except para tratar erros diferentes.

# try:
#     resultado = 100 / numero
# except ZeroDivisionError:
#     print("Não podes dividir por zero!")
# except ValueError:
#     print("Tens de escrever um número!")


# --- FUNÇÃO QUE REPETE ATÉ RECEBER VALOR VÁLIDO ---
# Combina while True com try/except para repetir até o utilizador
# escrever um valor válido. O return sai do loop quando o valor é válido.

# def pedir_numero(mensagem):
#     while True:
#         try:
#             return int(input(mensagem))
#         except ValueError:
#             print("Erro! Tens de escrever um número inteiro.")


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

# --- EX 1: pedir número decimal ---
def pedir_float(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Valor inválido. Por favor, introduza um número decimal.")


# --- EX 2: pedir número inteiro ---
def pedir_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor inválido. Por favor, introduza um número inteiro.")


# --- EX 3: mini menu usando as duas funções ---
while True:
    print("Escolha uma opção:")
    print("1. Pedir um número decimal")
    print("2. Pedir um número inteiro")
    print("3. Sair")

    escolha = input("Digite a sua escolha: ")

    if escolha == "1":
        numero_decimal = pedir_float("Digite um número decimal: ")
        print(f"Digitou o número decimal: {numero_decimal}")
    elif escolha == "2":
        numero_inteiro = pedir_inteiro("Digite um número inteiro: ")
        print(f"Digitou o número inteiro: {numero_inteiro}")
    elif escolha == "3":
        print("Saindo do programa.")
        break
    else:
        print("Opção inválida. Por favor, escolha novamente.")
