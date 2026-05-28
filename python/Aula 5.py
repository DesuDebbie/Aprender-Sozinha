# Exercicio 1

with open("log.txt", "w") as f:
    f.write("2024-01-15 - Login efectuado pelo utilizador Inês\n")
    f.write("2024-01-15 - Login efectuado pelo utilizador João\n")
    f.write("2024-01-15 - Login efectuado pelo utilizador Maria\n")
    f.write("2024-01-15 - Login efectuado pelo utilizador Carlos\n")

print("Log criado com sucesso!")

with open("log.txt", "r") as f:
    for linha in f:
        print(linha.strip())


# Exercicio 2

with open("erros.txt", "w") as f:
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Inês\n")
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador João\n")
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Maria\n")
    f.write("2024-01-15 - Erro: Falha na autenticação do utilizador Carlos\n")

print("Erros criados com sucesso!")

with open("erros.txt", "r") as f:
    for linha in f:
        print(linha.strip())
