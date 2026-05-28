# Projecto 1

funcionarios = [
    {
        "nome": "Inês",
        "departamento": "IT",
        "salario": 1500,
        "ativo": True
    },
    {
        "nome": "João",
        "departamento": "Recursos Humanos",
        "salario": 1200,
        "ativo": True
    },
    {
        "nome": "Maria",
        "departamento": "Marketing",
        "salario": 1300,
        "ativo": False
    },
    {
        "nome": "Carlos",
        "departamento": "Vendas",
        "salario": 1100,
        "ativo": True
    },
    {
        "nome": "Sofia",
        "departamento": "Financeiro",
        "salario": 1400,
        "ativo": False
    },
    {
        "nome": "Francisco",
        "departamento": "Logística",
        "salario": 1250,
        "ativo": True
    }
]

for funcionario in funcionarios:
    salario_anual = funcionario["salario"] * 12
    print(f"Salário anual de {funcionario['nome']}: {salario_anual} euros")

for ativo in funcionarios:
    if ativo["ativo"]:
        print(f"{ativo['nome']} está ativo.")
    else:
        print(f"{ativo['nome']} não está ativo.")

with open("funcionarios.txt", "w") as f:
    for funcionario in funcionarios:
        f.write(
            f"Nome: {funcionario['nome']}, Departamento: {funcionario['departamento']}, Salário: {funcionario['salario']} euros, Ativo: {funcionario['ativo']}\n")

print("Dados dos funcionários foram salvos no arquivo 'funcionarios.txt'.")

with open("funcionarios.txt", "r") as f:
    for linha in f:
        print(linha.strip())

try:
    with open("funcionarios.txt", "r") as f:
        conteudo = f.read()
except FileNotFoundError:
    print("O arquivo 'funcionarios.txt' não foi encontrado.")

print("Programa finalizado.")


# Projecto 2

tickets = [
    {
        "id": 1,
        "descricao": "Problema com o computador",
        "prioridade": "Alta",
        "resolvido": False
    },
    {
        "id": 2,
        "descricao": "Erro no software",
        "prioridade": "Média",
        "resolvido": True
    },
    {
        "id": 3,
        "descricao": "Dificuldade de acesso à rede",
        "prioridade": "Baixa",
        "resolvido": False
    },
    {
        "id": 4,
        "descricao": "Problema com a impressora",
        "prioridade": "Média",
        "resolvido": True
    },
    {
        "id": 5,
        "descricao": "Erro no sistema operacional",
        "prioridade": "Alta",
        "resolvido": False
    }
]


def resumo_ticket(t):
    status = "Resolvido" if t["resolvido"] else "Pendente"
    return f"Ticket ID: {t['id']}, Descrição: {t['descricao']}, Prioridade: {t['prioridade']}, Status: {status}"


for ticket in tickets:
    if not ticket["resolvido"]:
        print(resumo_ticket(ticket))

with open("tickets_abertos.txt", "w") as f:
    for ticket in tickets:
        if not ticket["resolvido"]:
            f.write(resumo_ticket(ticket) + "\n")
print("Tickets pendentes foram salvos no arquivo 'tickets_abertos.txt'.")

try:
    with open("tickets_abertos.txt", "r") as f:
        conteudo = f.read()
except FileNotFoundError:
    print("O arquivo 'tickets_abertos.txt' não foi encontrado.")

print("Programa finalizado.")

# Projecto 3

licencas_de_software = [
    {
        "nome": "Microsoft Office",
        "preco_mensal": 10,
        "ativo": True,
        "numero_utilizadores": 100
    },
    {
        "nome": "Adobe Photoshop",
        "preco_mensal": 20,
        "ativo": False,
        "numero_utilizadores": 50
    },
    {
        "nome": "AutoCAD",
        "preco_mensal": 30,
        "ativo": True,
        "numero_utilizadores": 30
    },
    {
        "nome": "Slack",
        "preco_mensal": 5,
        "ativo": True,
        "numero_utilizadores": 200
    },
    {
        "nome": "Zoom",
        "preco_mensal": 15,
        "ativo": False,
        "numero_utilizadores": 150
    }
]


def calcular_custo_anual(preco_mensal, numero_utilizadores):
    return preco_mensal * 12 * numero_utilizadores


with open("licencas_ativas.txt", "w") as f:
    for licenca in licencas_de_software:
        if licenca["ativo"]:
            custo = calcular_custo_anual(
                licenca["preco_mensal"], licenca["numero_utilizadores"])
            linha = f"Licença: {licenca['nome']} | Custo anual: {custo} euros"
            print(linha)
            f.write(linha + "\n")

print("Ficheiro criado!")

try:
    with open("licencas_ativas.txt", "r") as f:
        conteudo = f.read()
        print(conteudo)
except FileNotFoundError:
    print("Ficheiro não encontrado!")

print("Programa finalizado.")
