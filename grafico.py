import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
from database import conectar

import database
print(database.__file__)

def buscar_todos_produtos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT produto FROM historico")
    produtos = [row[0] for row in cursor.fetchall()]
    conn.close()
    return produtos

def buscar_historico_produto(produto):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT preco, data FROM historico
        WHERE produto = ?
        ORDER BY data ASC
    """, (produto,))
    resultados = cursor.fetchall()
    conn.close()
    return resultados

def gerar_grafico():
    produtos = buscar_todos_produtos()

    if not produtos:
        print("Nenhum dado encontrado no banco de dados.")
        return

    plt.figure(figsize=(12, 6))

    for produto in produtos:
        historico = buscar_historico_produto(produto)

        if not historico:
            continue

        precos = [row[0] for row in historico]
        datas = [datetime.strptime(row[1], "%d/%m/%Y %H:%M") for row in historico]

        plt.plot(datas, precos, marker="o", label=produto)

    plt.title("Histórico de Preços", fontsize=16)
    plt.xlabel("Data", fontsize=12)
    plt.ylabel("Preço (R$)", fontsize=12)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %H:%M"))
    plt.gcf().autofmt_xdate()
    plt.tight_layout()
    plt.savefig("static/historico_precos.png")
    plt.show()
    print("Gráfico salvo como historico_precos.png")

if __name__ == "__main__":
    gerar_grafico()