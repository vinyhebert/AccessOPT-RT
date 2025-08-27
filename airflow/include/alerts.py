# airflow/include/alerts.py
import os, smtplib
from email.mime.text import MIMEText
import requests

def send_email(subject: str, body: str):
    host=os.getenv("SMTP_HOST"); user=os.getenv("SMTP_USER"); pwd=os.getenv("SMTP_PASSWORD")
    port=int(os.getenv("SMTP_PORT", "587"))
    msg = MIMEText(body, "plain", "utf-8")
    msg['From']=os.getenv("ALERTS_FROM", "noreply@local")
    msg['To']=os.getenv("ALERTS_TO", "ops@local")
    msg['Subject']=subject
    with smtplib.SMTP(host, port) as s:
        s.starttls(); s.login(user, pwd); s.send_message(msg)


def send_webhook(text: str):
    url = os.getenv("ALERTS_WEBHOOK_URL")
    if not url:
        return
    try:
        requests.post(url, json={"text": text}, timeout=5)
    except Exception:
        pass