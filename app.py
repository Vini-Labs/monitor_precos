from flask import Flask, render_template
from database import conectar, criar_tabela
from grafico import gerar_grafico

app = Flask(__name__)
criar_tabela()  # garante que a tabela existe ao iniciar

def buscar_resumo_produtos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT produto, preco, data
        FROM historico
        WHERE id IN (
            SELECT MAX(id) FROM historico GROUP BY produto
        )
        ORDER BY produto ASC
    """)
    resultados = cursor.fetchall()
    conn.close()
    return resultados

@app.route("/")
def index():
    produtos = buscar_resumo_produtos()
    gerar_grafico()
    return render_template("index.html", produtos=produtos)

if __name__ == "__main__":
    app.run(debug=True)