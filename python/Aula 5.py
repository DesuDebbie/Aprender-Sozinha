# =============================================
# AULA 5: Ficheiros e Erros
# =============================================


# =============================================
# TEORIA
# =============================================

# O "with open()" abre o ficheiro e fecha-o automaticamente no fim,
# mesmo que haja erros. É sempre a forma correcta de abrir ficheiros.
# O "as f" é um apelido para o ficheiro. Podes chamar-lhe o que quiseres.

# with open("ficheiro.txt", "r") as f:
#     conteudo = f.read()


# --- MODOS DE ABERTURA ---
# "r" -> lê o ficheiro (read)
# "w" -> escreve, apaga o que existia (write)
# "a" -> acrescenta no fim sem apagar (append)


# --- LER UM FICHEIRO ---
# f.read() lê tudo de uma vez e guarda numa variável.
# O "for linha in f" lê linha a linha.
# O .strip() remove espaços e \n extra no fim de cada linha.

# ler tudo de uma vez:
# with open("ficheiro.txt", "r") as f:
#     conteudo = f.read()
#     print(conteudo)

# ler linha a linha:
# with open("ficheiro.txt", "r") as f:
#     for linha in f:
#         print(linha.strip())


# --- ESCREVER NUM FICHEIRO ---
# f.write() escreve texto no ficheiro.
# O \n no fim de cada linha cria uma nova linha.
# Os blocos de escrita e leitura têm de ser SEPARADOS, nunca um dentro do outro!

# escrever (apaga o anterior):
# with open("ficheiro.txt", "w") as f:
#     f.write("primeira linha\n")
#     f.write("segunda linha\n")

# acrescentar (não apaga):
# with open("ficheiro.txt", "a") as f:
#     f.write("terceira linha\n")


# --- TRY/EXCEPT ---
# Quando algo corre mal o Python lança um erro e o programa pára.
# O try/except apanha esse erro e trata dele sem o programa parar.
# FileNotFoundError é o erro específico quando o ficheiro não existe.

# try:
#     with open("ficheiro.txt", "r") as f:
#         conteudo = f.read()
# except FileNotFoundError:
#     print("Ficheiro não encontrado!")
#
# print("O programa continuou!")   # corre sempre, haja erro ou não


# --- ERROS COMUNS ---
# Verifica sempre o nome do ficheiro. Um typo cria um ficheiro novo!
# Os blocos de escrita e leitura têm de ser separados.
# O modo "w" apaga tudo o que existia! Se quiseres só acrescentar usa "a".


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

# --- EXERCÍCIO 1: criar e ler log.txt ---
with open("log.txt", "w") as f:
    f.write("2024-01-15 - Login efectuado pelo utilizador Inês\n")
    f.write("2024-01-15 - Login efectuado pelo utilizador João\n")
    f.write("2024-01-15 - Login efectuado pelo utilizador Maria\n")
    f.write("2024-01-15 - Login efectuado pelo utilizador Carlos\n")

print("Log criado com sucesso!")

with open("log.txt", "r") as f:
    for linha in f:
        print(linha.strip())


# --- EXERCÍCIO 1b: criar e ler erros.txt ---
with open("erros.txt", "w") as f:
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Inês\n")
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador João\n")
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Maria\n")
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Carlos\n")

print("Erros criados com sucesso!")

with open("erros.txt", "r") as f:
    for linha in f:
        print(linha.strip())


# --- EXERCÍCIO 2: acrescentar ao log.txt ---
with open("log.txt", "a") as f:
    f.write("2024-01-15 - Login efectuado pelo utilizador Sofia\n")
    f.write("2024-01-15 - Login efectuado pelo utilizador Francisco\n")

print("Novos logins adicionados com sucesso!")

with open("log.txt", "r") as f:
    for linha in f:
        print(linha.strip())


# --- EXERCÍCIO 2b: acrescentar ao erros.txt ---
with open("erros.txt", "a") as f:
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Sofia\n")
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Francisco\n")

print("Novos erros adicionados com sucesso!")

with open("erros.txt", "r") as f:
    for linha in f:
        print(linha.strip())


# --- EXERCÍCIO 3: try/except ---
try:
    with open("relatorio.txt", "r") as f:
        conteudo = f.read()
except FileNotFoundError:
    print("Erro: Ficheiro não encontrado!")

print("O programa continuou mesmo com o erro!")


# Exercicio 3

with open("acessos.txt",  "w") as f:
    f.write("2024-01-15 - Utilizador Inês acedeu ao painel de administração\n")
    f.write("2024-01-15 - Utilizador João acedeu ao painel de administração\n")
    f.write("2024-01-15 - Utilizador Maria acedeu ao painel de administração\n")
    f.write("2024-01-15 - Utilizador Carlos acedeu ao painel de administração\n")

print("Acessos criados com sucesso!")

with open("acessos.txt", "r") as f:
    for linha in f:
        print(linha.strip())


# Exercicio 4

with open("log.txt", "a") as f:
    f.write("2024-01-15 - Login efectuado pelo utilizador Sofia\n")
    f.write("2024-01-15 - Login efectuado pelo utilizador Francisco\n")

print("Novos logins adicionados com sucesso!")

with open("log.txt", "r") as f:
    for linha in f:
        print(linha.strip())


# Exercicio 5

with open("erros.txt", "a") as f:
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Sofia\n")
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Francisco\n")

print("Novos erros adicionados com sucesso!")

with open("erros.txt", "r") as f:
    for linha in f:
        print(linha.strip())


# Exercicio 6
try:
    with open("relatorio.txt", "r") as f:
        conteudo = f.read()
except FileNotFoundError:
    print("Erro: Ficheiro não encontrado!")

print("O programa continuou mesmo com o erro!")
