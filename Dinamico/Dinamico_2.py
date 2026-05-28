# =============================================
# SISTEMA COMPLETO COM MENU INTERACTIVO
# =============================================


# =============================================
# TEORIA
# =============================================

# --- INPUT ---
# O input() pausa o programa e espera que o utilizador escreva algo.
# O valor devolvido é sempre texto (str), por isso converte se precisares.

# nome = input("Escreve o teu nome: ")         # str
# idade = int(input("Escreve a tua idade: "))  # converte para int
# preco = float(input("Escreve o preço: "))    # converte para float


# --- WHILE TRUE ---
# Cria um loop infinito que só para quando encontra um break.
# Usa-se para menus que continuam a mostrar opções até o utilizador sair.

# while True:
#     opcao = input("Escolhe: ")
#     if opcao == "1":
#         fazer_algo()
#     elif opcao == "sair":
#         break   # sai do loop


# --- REGRAS IMPORTANTES ---
# conn.commit() só se usa após INSERT, UPDATE ou DELETE, nunca após SELECT!
# conn.close() fica sempre no final do script, fora do loop while.
# Cada opção do menu chama uma função diferente, o código fica organizado.


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

import sqlite3

conn = sqlite3.connect("clinica.db")
cursor = conn.cursor()


def ver_todas_as_consultas():
    cursor.execute("SELECT * FROM consultas")
    resultados = cursor.fetchall()
    if len(resultados) == 0:
        print("Nenhuma consulta encontrada.")
    else:
        for linha in resultados:
            print(
                f"ID: {linha[0]} | Médico ID: {linha[1]} | Paciente: {linha[2]} | Data: {linha[3]} | Preço: {linha[4]}")


def adicionar_consulta():
    medico_id = int(input("Digite o ID do médico: "))
    paciente = input("Digite o nome do paciente: ")
    data = input("Digite a data da consulta: ")
    preco = float(input("Digite o preço da consulta: "))
    cursor.execute(
        "INSERT INTO consultas (medico_id, paciente, data, preco) VALUES (?, ?, ?, ?)",
        (medico_id, paciente, data, preco))
    conn.commit()   # commit depois de INSERT!
    print(f"Consulta do paciente {paciente} inserida com sucesso!")


def apagar_consulta():
    ver_todas_as_consultas()
    consulta_id = int(input("Digite o ID da consulta que deseja apagar: "))
    cursor.execute("DELETE FROM consultas WHERE id = ?", (consulta_id,))
    conn.commit()   # commit depois de DELETE!
    print("Consulta apagada com sucesso!")


def buscar_consultas_por_medico():
    nome_medico = input("Digite o nome do médico: ")
    cursor.execute("""
        SELECT medicos.nome, consultas.paciente, consultas.data, consultas.preco
        FROM consultas
        JOIN medicos ON consultas.medico_id = medicos.id
        WHERE medicos.nome = ?
    """, (nome_medico,))
    resultados = cursor.fetchall()
    if len(resultados) == 0:
        print("Nenhuma consulta encontrada.")
    else:
        for linha in resultados:
            print(
                f"Médico: {linha[0]} | Paciente: {linha[1]} | Data: {linha[2]} | Preço: {linha[3]}")


def buscar_consultas_por_preco():
    preco_min = float(input("Digite o preço mínimo: "))
    cursor.execute("SELECT * FROM consultas WHERE preco > ?", (preco_min,))
    resultados = cursor.fetchall()
    if len(resultados) == 0:
        print("Nenhuma consulta encontrada.")
    else:
        for linha in resultados:
            print(
                f"ID: {linha[0]} | Médico ID: {linha[1]} | Paciente: {linha[2]} | Data: {linha[3]} | Preço: {linha[4]}")


while True:
    print("\n=== Sistema de Consultas ===\n")
    print("1. Ver todas as consultas")
    print("2. Adicionar uma consulta nova")
    print("3. Apagar uma consulta pelo id")
    print("4. Buscar consultas por médico")
    print("5. Buscar consultas por preço")
    print("6. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        ver_todas_as_consultas()
    elif opcao == "2":
        adicionar_consulta()
    elif opcao == "3":
        apagar_consulta()
    elif opcao == "4":
        buscar_consultas_por_medico()
    elif opcao == "5":
        buscar_consultas_por_preco()
    elif opcao == "6":
        print("Saindo...")
        break
    else:
        print("Opção inválida. Tente novamente.")

conn.close()
