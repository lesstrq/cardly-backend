from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import aiosmtplib
from itsdangerous import URLSafeTimedSerializer
from app.core.config import settings

serializer = URLSafeTimedSerializer(settings.SECRET_KEY)

async def send_email(
        recipient: str,
        subject: str,
        plain_content: str,
        html_content: str = ""
):
    sender = "admin@cardly.com"
    message = MIMEMultipart("alternative")
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = subject

    message_plain_text = MIMEText(plain_content, "plain", "utf-8")
    message.attach(message_plain_text)

    if html_content:
        message_html = MIMEText(html_content, "html", "utf-8")
        message.attach(message_html)

    await aiosmtplib.send(message, hostname="maildev", port=1025)

def generate_verification_token(email):
    return serializer.dumps(email, salt="email-confirm")

def confirm_verification_token(token, expiration=3600):
    try:
        email = serializer.loads(token, salt='email-confirm', max_age=expiration)
        return email
    except Exception:
        print(Exception)

async def send_verification_email(user_email: str):
    token = generate_verification_token(user_email)
    text = f"Please verify your email address by clicking the following link:\nhttp://localhost:8000/auth/verify-email?token={token}"
    await send_email(user_email, "Welcome to cardly!", text)