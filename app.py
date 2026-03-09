from flask import Flask, render_template, request
from telegram_alert import send_telegram

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/send_location")
def send_location():

    lat = request.args.get("lat")
    lng = request.args.get("lng")

    if lat and lng:

        link = f"https://www.google.com/maps?q={lat},{lng}"

        message = f"🚨 REAL GPS ALERT 🚨\nLocation:\n{link}"

        send_telegram(message)

        return "🚨 SOS sent successfully!"

    return "Failed to get location"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
