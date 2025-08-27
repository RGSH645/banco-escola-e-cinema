import sqlite3

# Conecta ou cria o banco de dados
banco = sqlite3.connect('escola.db')
cursor = banco.cursor()

# Cria a tabela alunos, se não existir
cursor.execute('''
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    idade INTEGER,
    nota REAL,
    turma TEXT
)
''')

# Insere dados de exemplo (somente se estiver vazio)
cursor.execute("SELECT COUNT(*) FROM alunos")
if cursor.fetchone()[0] == 0:
    dados_exemplo = [
        ("Ana", 15, 8.5, "A"),
        ("Bruno", 14, 7.0, "B"),
        ("Carla", 15, 6.8, "B"),
        ("Daniel", 16, 9.2, "C"),
        ("Elaine", 14, 7.5, "B"),
        ("Felipe", 15, 5.5, "A")
    ]
    cursor.executemany("INSERT INTO alunos (nome, idade, nota, turma) VALUES (?, ?, ?, ?)", dados_exemplo)
    banco.commit()

# -------- Tarefas do Exercício --------

print("\n1 Nome e nota de todos os alunos:")
cursor.execute("SELECT nome, nota FROM alunos")
print(cursor.fetchall())

print("\n2 Aluno com ID = 3:")
cursor.execute("SELECT * FROM alunos WHERE id = 3")
print(cursor.fetchall())

print("\n3 Alunos da turma 'B' com nota maior ou igual a 7:")
cursor.execute("SELECT * FROM alunos WHERE turma = 'B' AND nota >= 7")
print(cursor.fetchall())

banco.close()
