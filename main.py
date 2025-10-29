import random
from datetime import datetime
from email.message import EmailMessage
import pandas as pd
import smtplib
import passwords

HOST = "smtp.gmail.com"
PORT = 587
MY_EMAIL = "mohamed.ibraham98@gmail.com"

def send_mail(to, subject, body):
    msg = EmailMessage()
    msg['From'] = MY_EMAIL
    msg['Subject'] = subject
    msg['To'] = to
    msg.set_content(body)
    with smtplib.SMTP(HOST, port=PORT) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=passwords.PASSWORD)
        connection.send_message(msg)

df = pd.read_csv("birthdays.csv")

for (index, row) in df.iterrows():
    today = datetime.now()
    if today.month == row["month"] and today.day == row["day"]:
        letter = f"letter_templates/letter_{random.randint(1,3)}.txt"
        with open(letter, "r") as file:
            sample = file.read()
            ready_to_send = sample.replace("[NAME]", row["name"].strip())
            send_mail(to= row["email"], subject=f"Happy birthday {row["name"]}!", body=ready_to_send)
