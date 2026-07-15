import requests
from bs4 import BeautifulSoup

URLS = [
    "https://es.wikipedia.org/wiki/Minería_de_datos",
    "https://es.wikipedia.org/wiki/Web_scraping",
    "https://es.wikipedia.org/wiki/Motor_de_búsqueda",
    "https://es.wikipedia.org/wiki/Ciencia_de_datos",
    "https://es.wikipedia.org/wiki/Inteligencia_artificial"
]

def descargar_paginas():
    documentos = {}

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    for url in URLS:

        try:

            respuesta = requests.get(url, headers=headers)

            if respuesta.status_code == 200:

                soup = BeautifulSoup(respuesta.text, "html.parser")

                titulo = soup.find("h1").get_text()

                texto = ""

                for p in soup.find_all("p"):

                    texto += p.get_text() + " "

                documentos[titulo] = texto

                print(f"✓ Descargada: {titulo}")

            else:

                print("No se pudo descargar:", url)

        except Exception as e:

            print(e)

    return documentos