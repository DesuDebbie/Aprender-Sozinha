import sqlite3

conn = sqlite3.connect("clinica.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS medicos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        especialidade TEXT NOT NULL,
        ativo BOOLEAN NOT NULL
    )
""")

cursor.execute(
    "INSERT INTO medicos (nome, especialidade, ativo) VALUES ('Dra. Ines', 'Cardiologia', 1)")
cursor.execute(
    "INSERT INTO medicos (nome, especialidade, ativo) VALUES ('Dr. João', 'Dermatologia', 1)")
cursor.execute(
    "INSERT INTO medicos (nome, especialidade, ativo) VALUES ('Dra. Sofia', 'Pediatria', 0)")
cursor.execute(
    "INSERT INTO medicos (nome, especialidade, ativo) VALUES ('Dr. Carlos', 'Ortopedia', 1)")
conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS consultas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medico_id INTEGER,
    paciente TEXT NOT NULL,
    data TEXT NOT NULL,
    preco REAL NOT NULL
)
""")

cursor.execute("SELECT * FROM medicos")
resultados = cursor.fetchall()

for linha in resultados:
    print(
        f"ID: {linha[0]} | Nome: {linha[1]} | Especialidade: {linha[2]} | Ativo: {linha[3]}")


cursor.execute(
    "INSERT INTO consultas (medico_id, paciente, data, preco) VALUES (1, 'Maria', '2024-07-01', 150.00)")
cursor.execute(
    "INSERT INTO consultas (medico_id, paciente, data, preco) VALUES (2, 'João', '2024-07-02', 100.00)")
cursor.execute(
    "INSERT INTO consultas (medico_id, paciente, data, preco) VALUES (3, 'Ana', '2024-07-03', 120.00)")
cursor.execute(
    "INSERT INTO consultas (medico_id, paciente, data, preco) VALUES (4, 'Pedro', '2024-07-04', 130.00)")
cursor.execute(
    "INSERT INTO consultas (medico_id, paciente, data, preco) VALUES (1, 'Luisa', '2024-07-05', 150.00)")
conn.commit()

cursor.execute("SELECT * FROM consultas")
resultados = cursor.fetchall()

for linha in resultados:
    print(
        f"ID: {linha[0]} | Médico ID: {linha[1]} | Paciente: {linha[2]} | Data: {linha[3]} | Preço: {linha[4]}")

cursor.execute("SELECT * FROM medicos WHERE ativo = 1")
for linha in cursor.fetchall():
    print(f"Médico: {linha[1]} | Especialidade: {linha[2]}")

cursor.execute("SELECT * FROM consultas WHERE preco > 50")
resultados = cursor.fetchall()

for linha in resultados:
    print(
        f"ID: {linha[0]} | Médico ID: {linha[1]} | Paciente: {linha[2]} | Data: {linha[3]} | Preço: {linha[4]}")


cursor.execute("UPDATE medicos SET especialidade = 'Neurologia' WHERE id = 2")
conn.commit()

cursor.execute("SELECT * FROM medicos")
resultados = cursor.fetchall()

for linha in resultados:
    print(
        f"ID: {linha[0]} | Nome: {linha[1]} | Especialidade: {linha[2]} | Ativo: {linha[3]}")

cursor.execute("DELETE FROM consultas WHERE id = 3")
conn.commit()
cursor.execute("SELECT * FROM consultas")
resultados = cursor.fetchall()

for linha in resultados:
    print(
        f"ID: {linha[0]} | Médico ID: {linha[1]} | Paciente: {linha[2]} | Data: {linha[3]} | Preço: {linha[4]}")


cursor.execute("""
    SELECT medicos.nome, consultas.paciente, consultas.data, consultas.preco
    FROM consultas
    JOIN medicos ON consultas.medico_id = medicos.id
""")
for linha in cursor.fetchall():
    print(
        f"Médico: {linha[0]} | Paciente: {linha[1]} | Data: {linha[2]} | Preço: {linha[3]}")


conn.close()
