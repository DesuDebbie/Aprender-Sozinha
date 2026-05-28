# =============================================
# AULA 3: Listas e Loops
# =============================================


# =============================================
# TEORIA
# =============================================

# Uma LISTA guarda vários valores numa só variável.
# Os valores ficam entre [] separados por vírgulas.
# Pode guardar qualquer tipo de dados: textos, números, booleans.

# funcionarios = ["Ana", "Bruno", "Carla"]
# precos = [49.99, 120.00, 15.50]


# --- ÍNDICES ---
# Cada elemento tem uma posição chamada índice.
# A contagem começa SEMPRE no 0, não no 1!
# O índice -1 acede sempre ao último elemento.

# lista = ["Ana", "Bruno", "Carla"]
# print(lista[0])    # Ana (primeiro)
# print(lista[1])    # Bruno (segundo)
# print(lista[-1])   # Carla (último)


# --- OPERAÇÕES COM LISTAS ---
# lista.append("Eva")   -> adiciona "Eva" no fim da lista
# lista.remove("Bruno") -> remove "Bruno" da lista
# len(lista)            -> devolve o número de elementos


# --- LOOP COM FOR ---
# O for percorre cada elemento da lista um a um.
# A variável temporária (ex: funcionario) muda a cada volta.
# Podes chamar-lhe o que quiseres.

# for funcionario in funcionarios:
#     print(f"Nome: {funcionario}")


# --- LOOP COM RANGE ---
# range(n) gera números de 0 até n-1. O n não está incluído.
# range(inicio, fim) gera números do inicio até fim-1.

# for i in range(5):
#     print(i)   # 0, 1, 2, 3, 4

# for i in range(1, 6):
#     print(i)   # 1, 2, 3, 4, 5


# --- RANGE(LEN()) PARA DUAS LISTAS ---
# Quando tens duas listas na mesma ordem, usas range(len())
# para teres o índice i e acederes às duas ao mesmo tempo.

# for i in range(len(nomes)):
#     print(f"{nomes[i]} recebe {salarios[i]} euros")


# --- ACUMULADOR ---
# Para somar valores de uma lista, crias total = 0 antes do loop
# e vais somando dentro com total += valor.
# total += valor é o mesmo que total = total + valor, só mais curto.
# O print() do resultado fica SEMPRE fora do loop.

# total = 0
# for valor in lista:
#     total += valor
# print(total)   # fora do loop!


# --- SLICING DE STRINGS ---
# Tal como nas listas, podes cortar um pedaço de texto com índices.
# texto[9:] significa "da posição 9 até ao fim".
# O len() funciona em strings também, conta o número de caracteres.

# palavra = "servidor-web"
# print(palavra[9:])     # web
# print(len("backup"))   # 6


# --- IF DENTRO DE UM FOR ---
# Podes colocar um if dentro de um for para tomar
# decisões em cada volta do loop.

# for preco in licencas:
#     if preco > 100:
#         print(f"Licença cara: {preco} €")
#     else:
#         print(f"Licença acessível: {preco} €")


# --- ERROS COMUNS ---
# À direita do "in" vai sempre o nome da lista, nunca a variável temporária.
# A indentação (espaço) dentro do loop é obrigatória, senão o Python dá erro.

# ERRADO:
# for preco in preco:       <- mesmo nome dos dois lados!
# for preco in licencas:
# total += preco            <- sem indentação!

# CORRECTO:
# for preco in licencas:
#     total += preco


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

# --- EXERCÍCIO 1: lista, índices, append, len ---
funcionarios = ["Inês", "Angelo", "Francisco", "Micael", "Tiago", "Diogo"]

print(funcionarios[0])    # primeiro: Inês
print(funcionarios[-1])   # último: Diogo
funcionarios.append("Pedro")
print(len(funcionarios))  # 7


# --- EXERCÍCIO 2: loop + len fora do loop ---
licencas = [49.99, 99.99, 149.99, 199.99, 249.99]

for preco in licencas:
    print(f"Preço: {preco} euros")

print(f"Total de licenças: {len(licencas)}")  # fora do loop!


# --- EXERCÍCIO 3: if dentro do for ---
for preco in licencas:
    if preco > 100:
        print(f"Licença cara: {preco} €")
    else:
        print(f"Licença acessível: {preco} €")


# --- EXERCÍCIO 4: slicing de strings ---
servidores = ["servidor-web", "servidor-db",
              "servidor-mail", "servidor-backup", "servidor-teste"]

for servidor in servidores:
    parte = servidor[9:]       # corta a parte depois de "servidor-"
    if len(parte) > 5:         # tem mais de 5 letras?
        print(servidor)        # imprime o nome completo


# --- EXERCÍCIO 5: duas listas com range(len()) ---
salarios = [1500, 2000, 2500, 3000, 3500, 4000]

for i in range(len(funcionarios)):
    print(f"{funcionarios[i]} recebe {salarios[i]} euros")


# --- EXERCÍCIO 6: acumulador ---
id_ticket = [3, 5, 2, 8, 1, 4]
total = 0   # começa a zero antes do loop

for i in range(len(id_ticket)):
    total += id_ticket[i]   # soma cada id ao total

print(f"Total: {total}")    # fora do loop!
