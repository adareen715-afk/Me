from flask import Flask, request
app = Flask(__name__)

@app.route("/bot/webhook", methods=["POST"])
def webhook():
    print("وصلت رسالة من تيليجرام:", request.json)
    return {"ok": True}

@app.route("/")
def home():
    return "Bot is running!"

if __name__ == "__main__":
    app.run()
