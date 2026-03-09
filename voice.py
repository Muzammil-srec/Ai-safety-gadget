import speech_recognition as sr
from sms import send_sms
from location import get_location

def listen_for_help():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("You said:", text)

        if "help me" in text.lower():
            lat, lng, link = get_location()
            message = f"🚨 VOICE SOS ACTIVATED 🚨\nLocation:\n{link}"
            send_sms(message)

    except:
        print("Could not understand audio")