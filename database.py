import sqlite3

def conectar():
    return sqlite3.connect("precos.db")

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produto TEXT,
            preco REAL,
            data TEXT
        )
    """)
    conn.commit()
    conn.close()

def salvar_preco(produto, preco, data):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO historico (produto, preco, data)
        VALUES (?, ?, ?)
    """, (produto, preco, data))
    conn.commit()
    conn.close()

def buscar_historico(produto):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT preco, data FROM historico
        WHERE produto = ?
        ORDER BY data DESC
    """, (produto,))
    resultados = cursor.fetchall()
    conn.close()
    return resultados