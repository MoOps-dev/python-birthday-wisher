# Python Birthday Wisher
Simple python script to send automated birthday emails at a certain time, it's a good first practice of sending emails using python.

## Language practices within this project:
- Datetime library:
 
    ``` python
    today = datetime.now()
    if (today.month, today.day) == (row["month"], row["day"]):
    ```
- smtplib Library:
 
    ``` python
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
    ```
- Dealing with CSV files using Pandas Library:

    ``` python
    df = pd.read_csv("birthdays.csv")
    ```
  
    ``` python
    for (index, row) in df.iterrows():
    today = datetime.now()
    if (today.month, today.day) == (row["month"], row["day"]):
        letter = f"letter_templates/letter_{random.randint(1,3)}.txt"
        with open(letter, "r") as file:
            template = file.read()
            ready_to_send = template.replace("[NAME]", row["name"].strip())
            send_mail(to=row["email"], subject=f"Happy birthday {row["name"]}!", body=ready_to_send)
    ```

## Script Features:
- Pick a random birthday template as the email body from letter_template folder.
- Send emails for every row in birthdays.csv file if today's date matches the birthdate in the row.

