import schedule
import time
from datetime import datetime
from scraper import coletar_preco
from database import salvar_preco
from notifier import enviar_alerta

# ==============================
# CONFIGURAÇÕES — edite aqui
# ==============================
PRODUTOS = [
    {
        "nome": "Teclado Mecânico",
        "url": "https://www.mercadolivre.com.br/teclado-mecnico-hyperx-alloy-origins-preto-layout-br-preto-portugus-brasil/p/MLB15580684#polycard_client=search-desktop&be_origin=backend&wid=MLB4218863853&sid=search",
        "preco_alvo": 300.00
    },
    {
        "nome": "Monitor 27'",
        "url": "https://www.mercadolivre.com.br/monitor-lg-myview-smart-tela-ips-27-webos-thinq-home-air-play-screen-share-bluetooth-27sr73u-w/p/MLB49680999#polycard_client=search-desktop&be_origin=backend&wid=MLB4461533701&sid=search",
        "preco_alvo": 1200.00
    },
    {
        "nome": "SSD 1TB",
        "url": "https://www.mercadolivre.com.br/ssd-safe-gamer-1tb-sata-iii-550mbs-cor-preto/p/MLB52446120#polycard_client=search-desktop&be_origin=backend&wid=MLB5944507166&sid=search",
        "preco_alvo": 400.00
    },
]

EMAIL_DESTINO = "seu_email@gmail.com"
INTERVALO_HORAS = 3
# ==============================

def verificar_produto(produto):
    print(f"\n[{datetime.now().strftime('%d/%m/%Y %H:%M')}] Verificando: {produto['nome']}...")

    preco = coletar_preco(produto["url"])

    if preco is None:
        print(f"Não foi possível coletar o preço de {produto['nome']}.")
        return

    print(f"Preço atual: R$ {preco:.2f} | Preço alvo: R$ {produto['preco_alvo']:.2f}")

    salvar_preco(produto["nome"], preco, datetime.now().strftime("%d/%m/%Y %H:%M"))

    if preco <= produto["preco_alvo"]:
        print("Preço abaixo do alvo! Enviando alerta...")
        enviar_alerta(produto["nome"], preco, produto["preco_alvo"], produto["url"], EMAIL_DESTINO)
    else:
        print("Preço ainda acima do alvo. Nenhum alerta enviado.")

def verificar_todos():
    print(f"\n{'='*40}")
    print(f"Iniciando rodada — {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print(f"{'='*40}")
    for produto in PRODUTOS:
        verificar_produto(produto)

def iniciar():
    print(f"Monitor iniciado! Verificando {len(PRODUTOS)} produto(s) a cada {INTERVALO_HORAS}h...")
    verificar_todos()
    schedule.every(INTERVALO_HORAS).hours.do(verificar_todos)

    while True:
        schedule.run_pending()
        time.sleep(60)