import requests
from bs4 import BeautifulSoup
import json

URL = "https://ugelsanroman.gob.pe/"

def obtener_recientes():
    response = requests.get(URL, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    items = []

    # Selector del widget de "Entradas recientes"
    enlaces = soup.select(".widget_recent_entries a")

    for a in enlaces:
        titulo = a.get_text(strip=True)
        link = a.get("href")

        if titulo and link:
            items.append({
                "titulo": titulo,
                "url": link
            })

    return items[:3]  # solo 3

def main():
    recientes = obtener_recientes()
    print(json.dumps(recientes, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
