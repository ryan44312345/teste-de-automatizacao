import requests
from bs4 import BeautifulSoup

url = 'https://mail.google.com/mail/u/0/#inbox'

print('Acessando o site...')
response = requests.get(url)
print('Site acessado com sucesso!')

soup = BeautifulSoup(response.text, 'html.parser')

titulo_da_pagina = soup.select_one('title').text

print("-" * 20) 
print(f"O título da página é: {titulo_da_pagina.strip()}")