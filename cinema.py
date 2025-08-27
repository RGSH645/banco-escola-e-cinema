import sqlite3

# Conecta (ou cria) o banco de dados
banco = sqlite3.connect('cinema.db')
cursor = banco.cursor()

# Criação da tabela filmes
cursor.execute('''
CREATE TABLE IF NOT EXISTS filmes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT,
    genero TEXT,
    ano INTEGER,
    avaliacao REAL
)
''')

# Inserção de dados de exemplo (só se a tabela estiver vazia)
cursor.execute("SELECT COUNT(*) FROM filmes")
if cursor.fetchone()[0] == 0:
    filmes_exemplo = [
        ("Matrix", "Ação", 1999, 8.7),
        ("A Origem", "Ficção", 2010, 8.8),
        ("Vingadores", "Ação", 2012, 8.1),
        ("Interstellar", "Ficção", 2014, 8.6),
        ("Parasita", "Drama", 2019, 8.6),
        ("O Poderoso Chefão", "Crime", 1972, 9.2)
    ]
    cursor.executemany("INSERT INTO filmes (titulo, genero, ano, avaliacao) VALUES (?, ?, ?, ?)", filmes_exemplo)
    banco.commit()

# -------- Tarefas do Exercício --------

print("\n1 Títulos e gêneros de todos os filmes:")
cursor.execute("SELECT titulo, genero FROM filmes")
print(cursor.fetchall())

print("\n2 Todos os dados do filme 'Matrix':")
cursor.execute("SELECT * FROM filmes WHERE titulo = 'Matrix'")
print(cursor.fetchall())

print("\n3 Títulos e avaliações de filmes lançados após 2010:")
cursor.execute("SELECT titulo, avaliacao FROM filmes WHERE ano > 2010")
print(cursor.fetchall())

# Fechar conexão
banco.close()




