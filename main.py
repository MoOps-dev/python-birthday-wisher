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
    """Sends an email through Gmail"""

    msg = EmailMessage() # create an email message template
    msg['From'] = MY_EMAIL # set the 'from' field
    msg['Subject'] = subject # set the email title
    msg['To'] = to # set the 'to' field
    msg.set_content(body) # set the body of the email

    # open smtp connection
    with smtplib.SMTP(HOST, port=PORT) as connection:
        connection.starttls()
        # login to your email through smtp
        connection.login(user=MY_EMAIL, password=passwords.PASSWORD)
        # send email
        connection.send_message(msg)

# read the list of birthdays
df = pd.read_csv("birthdays.csv")

# iterate through the list of birthdays
for (index, row) in df.iterrows():
    today = datetime.now() # get today's date and time
    if (today.month, today.day) == (row["month"], row["day"]): # check if the birthdate of the row matches today
        letter = f"letter_templates/letter_{random.randint(1,3)}.txt" # pick a random letter template
        # open the letter template and replace [NAME] with the name from the current row
        with open(letter, "r") as file:
            template = file.read()
            ready_to_send = template.replace("[NAME]", row["name"].strip())
            send_mail(to=row["email"], subject=f"Happy birthday {row["name"]}!", body=ready_to_send)
