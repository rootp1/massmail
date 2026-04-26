import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import time

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "noreply-spark@iitr.ac.in"
APP_PASSWORD = "yqxfqzgonmvmbcwi"

SUBJECT = "Action required: IIT Roorkee SPARK Internship Form Re-Submission Notice"


def send_email(server, receiver_email):
    msg = MIMEMultipart("alternative")
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg["Subject"] = SUBJECT

    with open("email.html", "r", encoding="utf-8") as file:
        html_body = file.read()

    msg.attach(MIMEText(html_body, "html"))
    
    server.sendmail(SENDER_EMAIL, receiver_email, msg.as_string())
    print(f"Sent to {receiver_email}")


def main():
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)

    with open("recipients.txt", "r") as file:
        emails = file.readlines()

    for email in emails:
        email = email.strip()
        if email:
            send_email(server, email)
            time.sleep(1)

    server.quit()
    print("All emails sent successfully ✅")


if __name__ == "__main__":
    main()
