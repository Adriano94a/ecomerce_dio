import sqlite3

def get_connection():
    return sqlite3.connect("database/db.sqlite")

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nome TEXT,
                   descricao TEXT,
                   preco REAL,
                   imagem_url TEXT)
                   """)
    conn.commit()
    conn.close()