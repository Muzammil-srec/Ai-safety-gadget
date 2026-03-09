import os
from twilio.rest import Client

ACCOUNT_SID = os.getenv("TWILIO_SID")
AUTH_TOKEN = os.getenv("TWILIO_TOKEN")

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def send_sms(message):
    client.messages.create(
        body=message,
        from_="+13135461659",
        to="+919133139501"
    )