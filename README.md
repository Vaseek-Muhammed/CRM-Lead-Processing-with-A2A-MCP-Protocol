# CRM Lead Processing with AI & NLP

## 📌 Project Overview

**CRM Lead Processing with A2A/MCP Protocol – Email Parsing & Content Extraction** is an AI-powered automation system designed to help businesses manage large volumes of incoming emails efficiently.

Instead of manually reading emails, the system automatically fetches messages, extracts important customer information, classifies email intent using Natural Language Processing (NLP), and stores structured leads into a CRM database with real-time dashboard updates.

This project demonstrates how Artificial Intelligence can transform traditional customer relationship management workflows into intelligent automated pipelines.

---

## 🚀 Key Features

* ✅ Automated email fetching using IMAP protocol
* ✅ Email parsing (subject, sender, body, attachments)
* ✅ AI-based email classification
* ✅ Lead information extraction
* ✅ Duplicate lead prevention
* ✅ Real-time dashboard updates
* ✅ CSV export functionality
* ✅ Background email processing every 2 minutes
* ✅ Error logging for reliability

---

## 🧠 AI & NLP Capabilities

The system combines rule-based extraction and machine learning techniques:

### 🔹 Email Classification

* Model: **DistilBERT (Zero-shot Classification)**
* Categories:

  * Lead
  * Support
  * Spam
  * Follow-up

### 🔹 Information Extraction

* Regex-based extraction for:

  * Phone numbers
  * Email addresses
  * Company identification

### 🔹 NLP Processing

* Text cleaning using BeautifulSoup
* Semantic understanding using Transformers

---

## 🏗️ System Architecture

```
Gmail Inbox
     ↓
IMAP Email Fetcher
     ↓
Email Parser
     ↓
NLP Processing Layer
     ├── Regex Extraction
     └── DistilBERT Classification
     ↓
SQLite CRM Database
     ↓
Flask Dashboard (Real-Time Updates)
```

---

## 🛠️ Tech Stack

| Category          | Technology                |
| ----------------- | ------------------------- |
| Programming       | Python 3.12               |
| Backend           | Flask                     |
| AI/NLP            | Hugging Face Transformers |
| Model             | DistilBERT                |
| Database          | SQLite                    |
| Real-time Updates | Flask-SocketIO            |
| Email Protocol    | IMAP                      |
| Parsing           | email, BeautifulSoup      |
| Frontend          | HTML, CSS, JavaScript     |

---

## 📂 Project Structure

```
CRM-Lead-Processing/
│
├── app.py                  # Main Flask application
├── fetcher.py              # Email fetching logic
├── parser.py               # Email parsing module
├── classifier.py           # AI classification
├── database.py             # SQLite operations
├── templates/              # HTML templates
├── static/                 # CSS & JS files
├── models/                 # NLP models
├── requirements.txt
├── README.md
└── documentation/
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```
git clone https://github.com/YOUR_USERNAME/CRM-Lead-Processing.git
cd CRM-Lead-Processing
```

---

### 2️⃣ Create Virtual Environment

**Mac/Linux**

```
python3 -m venv venv
source venv/bin/activate
```

**Windows**

```
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Configure Email Credentials

Create `.env` file:

```
EMAIL=your_email@gmail.com
PASSWORD=app_password
IMAP_SERVER=imap.gmail.com
```

⚠️ Use Gmail App Password (not normal password).

---

### 5️⃣ Run Application

```
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

## 📊 Performance Results

| Metric                        | Result                 |
| ----------------------------- | ---------------------- |
| Email Classification Accuracy | 90%                    |
| Phone Extraction Accuracy     | 95%                    |
| Processing Speed              | ~4.2 seconds per batch |
| Dashboard Load Time           | < 2 seconds            |

---

## 📸 Application Screenshots

(Add screenshots here)

```
![Dashboard](screenshots/dashboard.png)
```

---

## 💡 Challenges & Solutions

| Challenge                         | Solution                 |
| --------------------------------- | ------------------------ |
| Gmail IMAP authentication issues  | Used App Password + 2FA  |
| Misclassification of mixed emails | Improved label prompts   |
| HTML email parsing errors         | BeautifulSoup cleaning   |
| Performance slowdown              | Limited batch processing |

---

## 🔮 Future Improvements

* Multi-language email support
* Cloud deployment (AWS/GCP)
* CRM integrations (Salesforce, Zoho)
* Lead scoring system
* SMS & social media integration
* Mobile dashboard

---

## 👨‍💻 Authors

**Vaseek Muhammed**
AI & Backend Developer

**Muhammed Anshad**

---

## 📚 References

* Hugging Face Transformers
* DistilBERT Model (MNLI)
* Flask Documentation
* Enron Email Dataset

---

## 📄 License

This project is developed for educational and research purposes.
