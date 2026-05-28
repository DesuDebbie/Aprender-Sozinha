# =============================================
# PYTHON + SQL DINÂMICO
# =============================================


# =============================================
# TEORIA
# =============================================

# --- QUERIES COM PARÂMETROS ---
# Em vez de fixar valores nas queries, usas ? como placeholder.
# Os valores passam numa tupla depois da query.
# A vírgula na tupla é obrigatória quando só tem um valor: (valor,)

# cursor.execute("SELECT * FROM produtos WHERE preco > ?", (preco_minimo,))
# cursor.execute("SELECT * FROM produtos WHERE preco > ? AND preco < ?", (preco_min, preco_max))


# --- PORQUÊ USAR PARÂMETROS ---
# Torna o código flexível, podes passar valores diferentes cada vez.
# É mais seguro, evita erros e problemas de segurança.
# É o que se usa no mundo real!


# --- FUNÇÕES QUE FAZEM QUERIES ---
# Em vez de repetires o código, crias funções reutilizáveis.
# A função recebe o cursor (e o conn se precisar de commit) como parâmetro.
# Usa return para devolver os resultados e depois tratas deles fora da função.

# def buscar_por_preco(cursor, preco_minimo):
#     cursor.execute("SELECT * FROM produtos WHERE preco > ?", (preco_minimo,))
#     return cursor.fetchall()

# def inserir_produto(conn, cursor, nome, preco, stock):
#     cursor.execute("INSERT INTO produtos (nome, preco, stock) VALUES (?, ?, ?)", (nome, preco, stock))
#     conn.commit()
#     print(f"Produto '{nome}' inserido!")


# --- JOIN COM PARÂMETROS ---
# Podes combinar JOIN com parâmetros para pesquisas dinâmicas.
# O ? no WHERE funciona da mesma forma.

# def buscar_consultas_por_medico(cursor, nome_medico):
#     cursor.execute("""
#         SELECT medicos.nome, consultas.paciente, consultas.data, consultas.preco
#         FROM consultas
#         JOIN medicos ON consultas.medico_id = medicos.id
#         WHERE medicos.nome = ?
#     """, (nome_medico,))
#     return cursor.fetchall()


# --- REGRAS IMPORTANTES ---
# conn.close() fica sempre fora de qualquer loop ou função, no final do script.
# Funções que só lêem dados precisam só do cursor.
# Funções que inserem, actualizam ou apagam precisam do conn para o commit.
# Menos código é sempre melhor: não uses JOIN se não precisas!


# =============================================
# EXERCÍCIOS CORRIGIDOS
# =============================================

import sqlite3

conn = sqlite3.connect("clinica.db")
cursor = conn.cursor()


# --- EX 1: buscar consultas por preço ---
def buscar_consultas_por_preco(cursor, preco_min):
    cursor.execute("SELECT * FROM consultas WHERE preco > ?", (preco_min,))
    return cursor.fetchall()


resultados = buscar_consultas_por_preco(cursor, 50)
for linha in resultados:
    print(
        f"ID: {linha[0]} | Médico ID: {linha[1]} | Paciente: {linha[2]} | Data: {linha[3]} | Preço: {linha[4]}")

resultados = buscar_consultas_por_preco(cursor, 100)
for linha in resultados:
    print(
        f"ID: {linha[0]} | Médico ID: {linha[1]} | Paciente: {linha[2]} | Data: {linha[3]} | Preço: {linha[4]}")

resultados = buscar_consultas_por_preco(cursor, 150)
for linha in resultados:
    print(
        f"ID: {linha[0]} | Médico ID: {linha[1]} | Paciente: {linha[2]} | Data: {linha[3]} | Preço: {linha[4]}")


# --- EX 2: inserir consulta ---
def inserir_consultas(conn, cursor, medico_id, paciente, data, preco):
    cursor.execute(
        "INSERT INTO consultas (medico_id, paciente, data, preco) VALUES (?, ?, ?, ?)",
        (medico_id, paciente, data, preco))
    conn.commit()
    print(f"Consulta do paciente {paciente} inserida com sucesso!")


inserir_consultas(conn, cursor, 1, "Luisa", "2024-07-05", 150.00)
inserir_consultas(conn, cursor, 4, "Pedro", "2024-07-04", 130.00)


# --- EX 3: buscar consultas por médico com JOIN ---
def buscar_consultas_por_medico(cursor, nome_medico):
    cursor.execute("""
        SELECT medicos.nome, consultas.paciente, consultas.data, consultas.preco
        FROM consultas
        JOIN medicos ON consultas.medico_id = medicos.id
        WHERE medicos.nome = ?
    """, (nome_medico,))
    return cursor.fetchall()


resultados = buscar_consultas_por_medico(cursor, "Dra. Ines")
for linha in resultados:
    print(
        f"Médico: {linha[0]} | Paciente: {linha[1]} | Data: {linha[2]} | Preço: {linha[3]}")

resultados = buscar_consultas_por_medico(cursor, "Dr. João")
for linha in resultados:
    print(
        f"Médico: {linha[0]} | Paciente: {linha[1]} | Data: {linha[2]} | Preço: {linha[3]}")


# --- EX A: buscar consultas por paciente com JOIN ---
def buscar_consultas_por_paciente(cursor, nome_paciente):
    cursor.execute("""
        SELECT medicos.nome, consultas.paciente, consultas.data, consultas.preco
        FROM medicos
        JOIN consultas ON consultas.medico_id = medicos.id
        WHERE consultas.paciente = ?
    """, (nome_paciente,))
    return cursor.fetchall()


resultados = buscar_consultas_por_paciente(cursor, "Maria")
for linha in resultados:
    print(
        f"Médico: {linha[0]} | Paciente: {linha[1]} | Data: {linha[2]} | Preço: {linha[3]}")

resultados = buscar_consultas_por_paciente(cursor, "Joana")
for linha in resultados:
    print(
        f"Médico: {linha[0]} | Paciente: {linha[1]} | Data: {linha[2]} | Preço: {linha[3]}")


# --- EX B: buscar médicos por especialidade (sem JOIN) ---
def buscar_medicos_por_especialidade(cursor, especialidade):
    cursor.execute("""
        SELECT nome, especialidade
        FROM medicos
        WHERE especialidade = ?
    """, (especialidade,))
    return cursor.fetchall()


resultados = buscar_medicos_por_especialidade(cursor, "Cardiologia")
for linha in resultados:
    print(f"Médico: {linha[0]} | Especialidade: {linha[1]}")

resultados = buscar_medicos_por_especialidade(cursor, "Dermatologia")
for linha in resultados:
    print(f"Médico: {linha[0]} | Especialidade: {linha[1]}")


conn.close()
