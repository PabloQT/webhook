from flask import Flask, request
import requests

app = Flask(__name__)

DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1415631992049111170/Hzr_vSfu6Lp8qST9oJep5k5_2yUJ68Z-A5NQYQfpK5j_x3j-CC-mICCOo9QKfewofWl7"  # replace with your webhook

@app.route("/", methods=["GET", "POST"])
def webhook():
    # Respond to test request
    if request.method == "GET":
        return "OK", 200

    # Forward data to Discord
    payload = request.json or {"content": "No content provided"}
    requests.post(DISCORD_WEBHOOK_URL, json=payload)
    return "Message sent to Discord!", 200
