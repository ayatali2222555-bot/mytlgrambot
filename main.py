from flask import Flask, request
import requests
import os

app = Flask(__name__)
TOKEN = "9204485008:AAF_o6iZqaSymtgR158xmsgoOBzqJk4iBEg"

@app.route("/", methods=["POST"])
def webhook():
    update = request.get_json(silent=True) or {}
    if "message" in update:
        chat_id = update["message"]["chat"]["id"]
        text = update["message"].get("text")
        if text:
            requests.post(
                f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                json={"chat_id": chat_id, "text": f"صدى: {text}"}
            )
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
