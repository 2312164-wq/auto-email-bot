import time
import os
import re
import imaplib
import email
import smtplib
from fastapi import FastAPI
from email.mime.text import MIMEText
from dotenv import load_dotenv
from groq import Groq

# =========================================
# 🔐 LOAD ENV
# =========================================
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

client = Groq(api_key=GROQ_API_KEY)

# =========================================
# 🧠 MEMORY MODULE
# =========================================
memory_db = []

def store_memory(data):
    memory_db.append(data)

# =========================================
# 📧 HELPER: EXTRACT EMAIL
# =========================================
def extract_email(raw):
    match = re.search(r'<(.+?)>', raw)
    return match.group(1) if match else raw

# =========================================
# 📥 READ EMAIL (REAL)
# =========================================
def read_inbox():
    print("📥 Simulated email received...")

    return {
        "from": "client@test.com",
        "subject": "Project Delay",
        "body": "Hey, why is the project delayed? Please update ASAP."
    }

# =========================================
# 🤖 GENERATE REPLY (GROQ)
# =========================================
def generate_reply(email_data):
    try:
        prompt = f"""
        You are a professional but friendly assistant.

        Reply to this email:

        Subject: {email_data['subject']}
        Message: {email_data['body']}

        Keep it polite, clear, and helpful.
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    except Exception as e:
        print("❌ Groq Error:", e)
        return "Thank you for your email. We will get back to you shortly."

# =========================================
# 📤 SEND EMAIL
# =========================================
def send_email(to_email, subject, content):
    print("\n📤 FAKE EMAIL SENT")
    print("To:", to_email)
    print("Subject:", subject)
    print("Message:\n", content)  
# =========================================
# 🤖 AUTO EMAIL BOT LOOP
# =========================================
def auto_email_bot():
    print("🤖 AI Email Bot is running...")

    while True:
        try:
            email_data = read_inbox()

            if email_data:
                print("\n📩 New Email Detected")
                print("From:", email_data["from"])
                print("Subject:", email_data["subject"])

                reply = generate_reply(email_data)

                to_email = extract_email(email_data["from"])

                send_email(to_email, email_data["subject"], reply)

                store_memory({
                    "incoming": email_data,
                    "reply": reply
                })

        except Exception as e:
            print("❌ System Error:", e)

        time.sleep(10)  # check every 10 seconds
#fastapi
app = FastAPI()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.get("/")
def home():
    return {"message": "Email AI running 🚀"}

@app.get("/check-email")
def check_email():

    # 👇 simulate email (later replace with real)
    email_data = {
        "from": "client@test.com",
        "subject": "Project Delay",
        "body": "Why is project delayed?"
    }

    prompt = f"""
    Reply to this email:

    Subject: {email_data['subject']}
    Message: {email_data['body']}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    reply = response.choices[0].message.content

    return {
        "status": "success",
        "reply": reply
    }
# =========================================
# ▶️ RUN
# =========================================
if __name__ == "__main__":
    auto_email_bot()