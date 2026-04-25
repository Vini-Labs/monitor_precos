import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def coletar_preco(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        preco_tag = soup.find("span", class_="andes-money-amount__fraction")

        if not preco_tag:
            print("Preço não encontrado. O site pode ter mudado a estrutura.")
            return None

        preco_texto = preco_tag.get_text().replace(".", "")
        preco = float(preco_texto)

        return preco

    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar o site: {e}")
        return None