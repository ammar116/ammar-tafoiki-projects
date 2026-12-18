import requests
import smtplib
from random import randint
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def get_verse(verse_number):
    response = requests.get(f"https://api.alquran.cloud/v1/ayah/{verse_number}")
    data = response.json()
    verse = data["data"]["text"]
    return verse 

def send_verse():
    verse = get_verse(randint(1, 6236))

    sender_email = 'ammartafoiki@gmail.com'
    receiver_email = 'ammartafoiki@gmail.com'
    password = "lkll zbce gmcf uysx"

    message = MIMEMultipart()
    message['From'] = sender_email
    message['To'] = receiver_email
    message['Subject'] = 'Quran Verse'
    message.attach(MIMEText(verse, 'plain', 'utf-8'))

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender_email, password)
    server.send_message(message)
    server.quit()

send_verse()