# 📈 Monitor de Preços

Aplicação que monitora preços de produtos no Mercado Livre e envia alertas por e-mail quando o preço cai abaixo de um valor definido.

## Funcionalidades

- Coleta automática de preços via web scraping
- Histórico de preços salvo em banco de dados SQLite
- Alerta por e-mail quando o preço alvo é atingido
- Monitoramento de múltiplos produtos simultaneamente
- Gráfico de evolução de preços
- Interface web para visualização dos dados

## Tecnologias utilizadas

- Python 3
- BeautifulSoup4
- Requests
- Flask
- Matplotlib
- SQLite3
- Schedule

## Como usar

1. Clone o repositório
2. Instale as dependências:
```bash
   pip install requests beautifulsoup4 schedule flask matplotlib python-dotenv
```
3. Crie um arquivo `credentials.env` na raiz com suas credenciais:
EMAIL_REMETENTE=seuemail@gmail.com
SENHA=sua_senha_de_app
4. Configure os produtos em `scheduler.py`
5. Rode o monitor:
```bash
   python main.py
```
6. Rode a interface web:
```bash
   python app.py
```
   Acesse **http://localhost:5000**

## Estrutura do projeto
monitor_precos/
├── static/
├── templates/
│   └── index.html
├── app.py
├── database.py
├── grafico.py
├── main.py
├── notifier.py
├── scheduler.py
└── scraper.py