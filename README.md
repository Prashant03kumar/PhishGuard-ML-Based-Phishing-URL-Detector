# 🛡️ Phishing Website Detection

A complete Machine Learning–based system to detect phishing websites using Random Forest, FastAPI backend, and a Tailwind CSS frontend.

This project extracts URL, domain, DNS, SSL, and metadata features from a given website and predicts whether the URL is **Safe** or **Phishing** along with a **risk score**.

---

## 📂 Project Structure

phishingWebsiteDetection/
│
├── api/
│ ├── main.py # FastAPI backend
│ ├── feature_extraction.py # Extracts 41 features from URL
│
├── model/
│ ├── phishing_rf_42.pkl # Trained Random Forest model
│ ├── scaler.pkl # StandardScaler for feature normalization
│
├── frontend/
│ ├── index.html # User interface
│ ├── script.js # Fetches API data, updates UI
│ ├── output.css # Tailwind-generated CSS
│
├── test/
│ ├── test.py # Manual testing script for URLs
│
├── requirements.txt
└── README.md

---

## 🧠 Machine Learning Model

### ✔ Model Used

- **Random Forest Classifier**
- 42 handcrafted features
- Achieved ~**97% accuracy** on test set

### ✔ Extracted Feature Categories

- URL structural analysis
- Domain analysis
- Character frequency
- DNS records
- SSL certificate presence
- WHOIS information
- Redirect count
- Google index checks
- Shortened URL detection

---

## 🚀 Tech Stack

| Component              | Technology                       |
| ---------------------- | -------------------------------- |
| **Backend**            | FastAPI (Python)                 |
| **Frontend**           | HTML + Tailwind CSS + JavaScript |
| **ML Model**           | Random Forest (Sklearn)          |
| **Feature Extraction** | tldextract, whois, DNS, SSL      |

---

## 🛠️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB/phishingWebsiteDetection.git
cd phishingWebsiteDetection
```

Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Backend (FastAPI Server)

```bash
uvicorn api.main:app --reload
```

### API will run at:

👉 http://127.0.0.1:8000
👉 http://127.0.0.1:8000/docs
(Swagger UI)

Run Frontend

```bash
frontend/index.html
```

## Tech Stack

### Machine Learning

- Random Forest Classifier
- StandardScaler
- Numpy / Pandas

### Backend

- FastAPI
- Uvicorn
- Joblib

### Frontend

- Tailwind CSS
- HTML / JavaScript
- Fetch API
