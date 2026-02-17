import os
from dotenv import load_dotenv
import requests

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

if not TOKEN or not CHAT_ID:
    raise ValueError("Faltan variables de entorno TELEGRAM_TOKEN o CHAT_ID")

TELEGRAM_API = f"https://api.telegram.org/bot{TOKEN}"

def enviar_alerta(mensaje):
    try:
        response = requests.post(
            f"{TELEGRAM_API}/sendMessage",
            data={
                "chat_id": CHAT_ID,
                "text": mensaje,
                "parse_mode": "HTML",
                "disable_web_page_preview": True
            },
            timeout=10
        )

        response.raise_for_status()
        print("✅ Alerta enviada correctamente")

    except requests.exceptions.RequestException as e:
        print("❌ Error enviando alerta:", e)









