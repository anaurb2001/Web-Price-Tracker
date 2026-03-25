import requests
import time
from bs4 import BeautifulSoup
from plyer import notification

URL_PRODUS = "https://grama.shop/categorii/rochii/"
PRET_TARGET = 400.0  # Primești alertă dacă scade sub 400 RON
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


def trimite_notificare(pret):
    notification.notify(
        title="Alertă Preț Rochie!",
        message=f"Prețul a scăzut la {pret} RON. Verifică site-ul!",
        app_name="Price Tracker Raul",
        timeout=10
    )


def verifica_pretul():
    raspuns = requests.get(URL_PRODUS, headers=HEADERS)

    soup = BeautifulSoup(raspuns.content, "html.parser")

    # Căutăm întâi în tag-ul <ins> (care apare doar la reduceri)
    container_pret = soup.find("ins")

    # Dacă nu e la reducere, căutăm prețul normal
    if not container_pret:
        container_pret = soup.find("span", class_="woocommerce-Price-amount amount")

    # Extragem textul
    text_brut = container_pret.get_text()

    # Eliminăm "lei, spațiile goale și caracterul special &nbsp; (\xa0)
    curat = text_brut.replace("lei", "").replace("LEI", "").replace("\xa0", "").strip()

    # Dacă prețul are virgulă (ex: 390,00), o transformăm în punct pentru float
    curat = curat.replace(",", ".")

    pret_numeric = float(curat)

    if pret_numeric <= PRET_TARGET:
        trimite_notificare(pret_numeric)
        return True
    else:
        return False


if __name__ == "__main__":
    print("Sistemul de monitorizare a pornit")
    while True:
        a_scazut = verifica_pretul()
        if a_scazut:
            break
        time.sleep(1800)  # 1800 secunde = 30 minute