import os
from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup
import csv
import time
import html
from telegram_alertas import enviar_alerta

# =========================
# CARGAR VARIABLES DE ENTORNO
# =========================
load_dotenv()
URL = os.getenv("URL")
INTERVALO = int(os.getenv("INTERVALO", 300))  

if not URL:
    raise ValueError("Falta la variable URL en el .env")

# =========================
# CONFIGURACIÓN
# =========================
URL_BASE = URL
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36"
}

PAGINAS_A_REVISAR = 1
ARCHIVO_VISTOS = "ofertas_vistas.csv"

# =========================
# UTILIDADES
# =========================
def cargar_links_vistos():
    if not os.path.exists(ARCHIVO_VISTOS):
        return set()
    with open(ARCHIVO_VISTOS, newline="", encoding="utf-8") as f:
        return {row[0] for row in csv.reader(f) if row}

def limpiar_link(link):
    link = link.split("?")[0].split("#")[0]
    if link.startswith("/"):
        link = "https://co.computrabajo.com" + link
    return link

# =========================
# SCRAPING + ALERTA
# =========================
def revisar_ofertas():
    print("🔍 Revisando ofertas nuevas...")
    vistos = cargar_links_vistos()
    nuevas = []
    nuevos_links = set()
    titulos_vistos = {link.split("||")[0] for link in vistos}  # usamos título como clave

    for pagina in range(1, PAGINAS_A_REVISAR + 1):
        url = URL_BASE if pagina == 1 else f"{URL_BASE}?p={pagina}"

        try:
            response = requests.get(url, headers=HEADERS, timeout=20)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"⚠️ Error al acceder a {url}: {e}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        ofertas = soup.find_all("article", class_="box_offer")[:20]

        for oferta in ofertas:
            link_tag = oferta.select_one("h2 a")
            if not link_tag:
                continue

            titulo = html.escape(link_tag.get_text(strip=True))
            link_limpio = limpiar_link(link_tag["href"])

            # solo ofertas que siguen la estructura
            if "/ofertas-de-trabajo/oferta-de-trabajo-" not in link_limpio:
                continue

            nuevos_links.add(f"{titulo}||{link_limpio}")  # guardamos título+link

            # solo agregamos si el título no ha sido visto
            if titulo not in titulos_vistos:
                nuevas.append((titulo, link_limpio))
                titulos_vistos.add(titulo)

    # =========================
    # ALERTA TELEGRAM
    # =========================
    if nuevas:
        mensaje = "🚨 <b>NUEVAS OFERTAS REMOTAS COLOMBIA</b>\n\n"
        for titulo, link in nuevas:
            mensaje += f"📌 <b>{titulo}</b>\n🔗 <a href='{link}'>Ver oferta</a>\n\n"
        enviar_alerta(mensaje)
        print(f"✅ {len(nuevas)} nuevas enviadas a Telegram")
    else:
        print("😴 No hay ofertas nuevas")

    # =========================
    # GUARDAR SNAPSHOT
    # =========================
    vistos.update(nuevos_links)
    with open(ARCHIVO_VISTOS, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for item in vistos:
            writer.writerow([item])

# =========================
# LOOP AUTOMÁTICO
# =========================
if __name__ == "__main__":
    while True:
        print("🟢 Script activo...")
        try:
            revisar_ofertas()
        except Exception as e:
            print("❌ Error:", e)

        print(f"⏳ Esperando {INTERVALO} segundos...\n")
        time.sleep(INTERVALO)

