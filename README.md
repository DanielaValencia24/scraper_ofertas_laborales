# 🚨 Bot de Alertas – Ofertas Remotas (Computrabajo)

Bot en Python que revisa ofertas remotas en Computrabajo y envía notificaciones a Telegram cuando detecta nuevas publicaciones.

---

## ✅ ¿Qué hace?

- Revisa automáticamente la página configurada.
- Detecta ofertas nuevas.
- Evita enviar ofertas repetidas.
- Envía alertas a Telegram.
- Se ejecuta cada cierto tiempo automáticamente.

---

## 🛠 Tecnologías

- Python
- Requests
- BeautifulSoup
- Telegram Bot API
- python-dotenv

---

⚙️ Variables de entorno

Este proyecto utiliza un archivo .env para manejar datos sensibles como el token de Telegram.

Por razones de seguridad, el archivo .env no está incluido en el repositorio.

Si deseas ejecutar el proyecto, debes crear tu propio archivo .env en la raíz del proyecto con el siguiente contenido:

TELEGRAM_TOKEN=
CHAT_ID=
URL=https://co.computrabajo.com/empleos-en-remoto
INTERVALO=3600  # Tiempo en segundos (1 hora)