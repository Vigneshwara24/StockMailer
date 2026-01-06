import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

def send_email(html_body):
    sender_email = os.getenv("EMAIL_ID")
    app_password = os.getenv("EMAIL_PASSWORD")
    receiver_email = sender_email

    msg = MIMEMultipart("alternative")
    msg["Subject"] = "🇮🇳 Daily Indian Stock Market Report"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    html_part = MIMEText(html_body, "html")
    msg.attach(html_part)

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, app_password)
    server.send_message(msg)
    server.quit()

    print("✅ HTML Email sent successfully!")
