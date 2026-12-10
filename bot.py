import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ["TELEGRAM_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"
BLOG_URL = "https://technafursatz.blogspot.com/"

@app.get("/")
def home():
    return "Techna Fursa Visitor is running!", 200

@app.post("/webhook")
def webhook():
    update = request.get_json(silent=True) or {}
    message = update.get("message") or {}
    chat = message.get("chat") or {}
    chat_id = chat.get("id")
    text = (message.get("text") or "").strip()

    if chat_id and text.startswith("/start"):
        reply = (
            "🤖 Karibu Techna Fursa TZ!\n\n"
            "Pata taarifa za fursa za kazi, masomo, "
            "teknolojia na kujipatia kipato.\n\n"
            "Bonyeza kitufe hapa chini kutembelea blog yetu."
        )

        keyboard = {
            "inline_keyboard": [[
                {
                    "text": "📖 TEMBELEA TECHNA FURSA TZ",
                    "url": BLOG_URL
                }
            ]]
        }

        requests.post(
            f"{API}/sendMessage",
            json={
                "chat_id": chat_id,
                "text": reply,
                "reply_markup": keyboard
            },
            timeout=15
        )

    return {"ok": True}, 200


def setup_webhook():
    base_url = os.getenv("RENDER_EXTERNAL_URL")

    if base_url:
        try:
            response = requests.post(
                f"{API}/setWebhook",
                json={"url": base_url.rstrip("/") + "/webhook"},
                timeout=20
            )
            print("Webhook setup:", response.text)
        except Exception as error:
            print("Webhook error:", error)


setup_webhook()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "10000"))
    )
