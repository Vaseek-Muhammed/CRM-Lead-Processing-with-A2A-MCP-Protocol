import torch
from flask import Flask, render_template, request, jsonify
from flask_caching import Cache
from flask_socketio import SocketIO, emit
import sys
import os
import imaplib
import email
from email.header import decode_header
from datetime import datetime, timedelta
from transformers import pipeline
import threading
import re
import logging
import time
import sqlite3

# -------------------------------------------------
# Logging
# -------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -------------------------------------------------
# BASE PATH FIX (VERY IMPORTANT)
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(BASE_DIR, "src")
DB_PATH = os.path.join(BASE_DIR, "db", "crm.db")

if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

try:
    from crm import init_db, add_lead, get_leads
    logger.info("CRM module imported successfully")
except ImportError as e:
    logger.error("Failed to import crm module: %s", e)
    raise

# -------------------------------------------------
# Flask App Setup
# -------------------------------------------------
app = Flask(__name__)
app.config["SECRET_KEY"] = "your-secret-key-here-2025"
app.config["CACHE_TYPE"] = "simple"

cache = Cache(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# # -------------------------------------------------
# # Gmail Credentials (KEEP FOR NOW)
# # -------------------------------------------------
# EMAIL = "vaseekaitinos@gmail.com"
# PASSWORD = "dnujchbycepeigub"
# IMAP_SERVER = "imap.gmail.com"

# -------------------------------------------------
# Load AI Model
# -------------------------------------------------
try:
    classifier = pipeline(
        "zero-shot-classification",
        model="typeform/distilbert-base-uncased-mnli",
        device=0 if torch.cuda.is_available() else -1
    )
except Exception as e:
    logger.error("Failed to load model: %s", e)
    classifier = None

# -------------------------------------------------
# Globals
# -------------------------------------------------
lock = threading.Lock()
REFRESH_INTERVAL = 120
MAX_EMAILS = 20

# -------------------------------------------------
# Helper Functions
# -------------------------------------------------
def extract_phone(text):
    match = re.search(r"\b\d{10}\b|\+\d{10,12}", text)
    return match.group(0) if match else "Not found"

def authenticate_user():
    return True  # Placeholder

# -------------------------------------------------
# Initialize Database
# -------------------------------------------------
init_db(DB_PATH)

# -------------------------------------------------
# Fetch & Classify Emails
# -------------------------------------------------
def fetch_and_classify_emails(date_filter="today"):
    if not classifier:
        return []

    try:
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")

        if date_filter == "today":
            date_str = datetime.now().strftime("%d-%b-%Y")
            _, data = mail.search(None, f'SINCE "{date_str}"')
        elif date_filter == "yesterday":
            date_str = (datetime.now() - timedelta(days=1)).strftime("%d-%b-%Y")
            _, data = mail.search(None, f'SINCE "{date_str}"')
        else:
            _, data = mail.search(None, "ALL")

        mail_ids = data[0].split()[:MAX_EMAILS]
        emails = []
        texts = []

        for num in mail_ids:
            _, msg_data = mail.fetch(num, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])

            subject, encoding = decode_header(msg["Subject"])[0]
            subject = subject.decode(encoding or "utf-8") if isinstance(subject, bytes) else subject
            from_ = msg.get("From", "")

            content = ""
            if msg.is_multipart():
                for part in msg.walk():
                    if part.get_content_type() == "text/plain":
                        content = part.get_payload(decode=True).decode(errors="ignore")
            else:
                content = msg.get_payload(decode=True).decode(errors="ignore")

            email_addr = from_.split("<")[-1].replace(">", "")
            phone = extract_phone(content)

            texts.append(subject + " " + content[:100])
            emails.append({
                "name": from_.split("<")[0].strip(),
                "email": email_addr,
                "phone": phone,
                "content": content[:200]
            })

        if texts:
            labels = ["Lead", "Support", "Spam", "Follow-up"]
            results = classifier(texts, labels)
            for email_data, result in zip(emails, results):
                email_data["classification"] = result["labels"][0]

        mail.logout()
        return emails

    except Exception as e:
        logger.error("Email fetch error: %s", e)
        return []

# -------------------------------------------------
# Background Worker
# -------------------------------------------------
def background_task():
    while True:
        try:
            emails = fetch_and_classify_emails()
            with lock:
                conn = sqlite3.connect(DB_PATH)
                cur = conn.cursor()
                for e in emails:
                    cur.execute(
                        "INSERT OR IGNORE INTO leads (name, email, phone, classification, date) VALUES (?, ?, ?, ?, ?)",
                        (
                            e["name"],
                            e["email"],
                            e["phone"],
                            e["classification"],
                            datetime.now().strftime("%Y-%m-%d")
                        )
                    )
                conn.commit()
                conn.close()

            socketio.emit("update", {
                "emails": emails,
                "current_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST")
            })

        except Exception as e:
            logger.error("Background task error: %s", e)

        time.sleep(REFRESH_INTERVAL)

# -------------------------------------------------
# Routes
# -------------------------------------------------
@app.route("/")
def home():
    return render_template(
        "dashboard.html",
        emails=[],
        current_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
        loading=True
    )

@app.route("/api/filter", methods=["POST"])
def filter_emails():
    data = request.json
    date_filter = data.get("date_filter", "today")
    emails = fetch_and_classify_emails(date_filter)
    return jsonify({
        "emails": emails,
        "current_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST")
    })

# -------------------------------------------------
# Start App
# -------------------------------------------------
if __name__ == "__main__":
    threading.Thread(target=background_task, daemon=True).start()
    socketio.run(app, host="127.0.0.1", port=5000, debug=True)
