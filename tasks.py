import time

import dramatiq
from dramatiq.brokers.redis import RedisBroker
from dramatiq.results.backends import RedisBackend
from dramatiq.results import Results
import redis
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv
load_dotenv()
redis_client = redis.Redis(host='localhost', port=6379, db=0)

result_backend = RedisBackend(url=os.getenv("redis_backend"))
redis_broker = RedisBroker(url=os.getenv("redis_backend"))
redis_broker.add_middleware(Results(backend=result_backend))
dramatiq.set_broker(redis_broker)



@dramatiq.actor(store_results=True , max_retries=3 , min_backoff=1000 , max_backoff=10000)
def send_email(recipient: str, subject: str, body: str,requester:str):
    print(f"Sending email to {recipient}: {subject}")
    result = {"status": "done", "recipient": recipient}
    redis_client.publish(f"client:{requester}", '{"status":"queued"}')
       
    try:
        redis_client.publish(f"client:{requester}", '{"status":"processing"}')
        
        # Configure your email settings
        sender_email = os.getenv("sender_email")
        sender_password = os.getenv("gmail_password")
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        
        # Create message
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = recipient
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))
        
        # Send email
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(message)
        
        redis_client.publish(f"client:{requester}", '{"status":"done"}')
        result["status"] = "success"
    except Exception as e:
        redis_client.publish(f"client:{requester}", '{"status":"failed"}')
        result["status"] = "failed"
        result["error"] = str(e)
        print(f"Error sending email: {e}")

    return result
    # 👂 notify client that email is being processed
    # your email logic here
    
@dramatiq.actor
def process_image(image_path: str):
    print(f"Processing image: {image_path}")
    # your image processing logic here