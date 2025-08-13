import smtplib, ssl, json, requests
from email.mime.text import MIMEText
from .config import settings

def send_email(subject: str, body: str):
    if not settings.SMTP_HOST or not settings.ALERT_EMAIL_TO:
        return
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = settings.SMTP_USER
    msg["To"] = settings.ALERT_EMAIL_TO

    ctx = ssl.create_default_context()
    with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
        server.starttls(context=ctx)
        if settings.SMTP_USER and settings.SMTP_PASS:
            server.login(settings.SMTP_USER, settings.SMTP_PASS)
        server.sendmail(settings.SMTP_USER, [settings.ALERT_EMAIL_TO], msg.as_string())

def send_slack(text: str):
    if not settings.SLACK_WEBHOOK_URL:
        return
    try:
        requests.post(settings.SLACK_WEBHOOK_URL, data=json.dumps({"text": text}),
                      headers={"Content-Type": "application/json"}, timeout=5)
    except Exception:
        pass
