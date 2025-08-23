import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    APP_ENV: str = os.getenv("APP_ENV", "dev")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change_me")
    DB_URL: str = os.getenv("DB_URL", "sqlite:///./safesight.db")
    SMTP_HOST: str = os.getenv("SMTP_HOST", "")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER: str = os.getenv("SMTP_USER", "")
    SMTP_PASS: str = os.getenv("SMTP_PASS", "")
    ALERT_EMAIL_TO: str = os.getenv("ALERT_EMAIL_TO", "")
    SLACK_WEBHOOK_URL: str = os.getenv("SLACK_WEBHOOK_URL", "")
    VIDEO_SOURCE: str = os.getenv("VIDEO_SOURCE", "0")
    YOLO_MODEL: str = os.getenv("YOLO_MODEL", "yolov8n.pt")  # replace with PPE weights for best results
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")

settings = Settings()
