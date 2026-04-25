import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

def enviar_alerta(produto, preco_atual, preco_alvo, url, email_destino):
    load_dotenv()
    EMAIL_REMETENTE = os.getenv("EMAIL_REMETENTE")
    SENHA = os.getenv("SENHA")

    assunto = f" Alerta de preço: {produto}"

    corpo = f"""
    Boas notícias! O preço do produto que você monitora caiu.

    Produto: {produto}
    Preço atual: R$ {preco_atual:.2f}
    Seu preço alvo: R$ {preco_alvo:.2f}
    Link: {url}

    Corra antes que suba!
    """

    msg = MIMEMultipart()
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = email_destino
    msg["Subject"] = assunto
    msg.attach(MIMEText(corpo, "plain"))

    try:
        servidor = smtplib.SMTP("smtp.gmail.com", 587)
        servidor.starttls()
        servidor.login(EMAIL_REMETENTE, SENHA)
        servidor.sendmail(EMAIL_REMETENTE, email_destino, msg.as_string())
        servidor.quit()
        print("E-mail de alerta enviado com sucesso!")
    except Exception as e:
        print(f"Erro ao enviar e-mail: {e}")