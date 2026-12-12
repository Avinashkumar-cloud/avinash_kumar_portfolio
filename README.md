# Avinash Kumar — Dynamic Cybersecurity Portfolio & Gemini AI Assistant

[![Status](https://img.shields.io/badge/Status-Active%20%26%20Defending-10b981?style=for-the-badge&logo=shield)](https://github.com/Avinashkumar-cloud)
[![Backend](https://img.shields.io/badge/Backend-Python%20%7C%20Flask%20%7C%20SQLAlchemy-3b82f6?style=for-the-badge&logo=python)](https://github.com/Avinashkumar-cloud)
[![AI](https://img.shields.io/badge/AI%20Assistant-Google%20Gemini%201.5%20Flash-22d3ee?style=for-the-badge&logo=google)](https://github.com/Avinashkumar-cloud)
[![Deploy](https://img.shields.io/badge/Deployment-Render%20Free%20Tier-46e3b7?style=for-the-badge&logo=render)](https://render.com)
[![License](https://img.shields.io/badge/License-MIT-gray?style=for-the-badge)](LICENSE)

> A modern, dynamic cybersecurity portfolio powered by **Python Flask**, **SQLite**, and **Google Gemini Free-Tier AI**. Features a dark cyber aesthetic, real-time particle constellation canvas, terminal profile HUD, expandable photo lightbox, an admin management console (`/admin`), and an intelligent interactive chatbot (`AVi`).

---

## 🛡️ Overview

This repository hosts the dynamic personal portfolio and AI career assistant of **Avinash Kumar**, a Cybersecurity Analyst & Network Engineer specializing in:
- **Vulnerability Assessment & Penetration Testing (VAPT)** (OWASP ZAP, Burp Suite, Kali Linux)
- **Threat Monitoring & SIEM Analysis**
- **Network Security & Topology Simulation** (Cisco Packet Tracer, Firewalls, ACLs)
- **Cloud Infrastructure** (AWS EC2, S3, RDS, Linux & Windows Admin)
- **AI/ML Security Automation** (Python, Gemini API, Streamlit, Flask)

---

## ✨ Key Features

- **🤖 AVi — Embedded Gemini AI Security Assistant**:
  - A responsive floating chat widget positioned at the bottom-right.
  - Contextually trained on all database records (Experience, Skills, Projects, Certifications, Education).
  - Handles queries like *"Tell me about Avinash's experience"*, *"What are his top skills?"*, *"Which projects relate to network defense?"*.
  - Calls `POST /api/chat` using `google-generativeai` with automated zero-crash fallback logic.
  - Zero client-side API key exposure for strict security.

- **🎛️ Protected Admin Management Console (`/admin`)**:
  - Password-protected management dashboard (`/admin/login`).
  - View, add, update, and delete entries for Experience, Skills, Projects, Certifications, Education, Leadership, and Profile details.

- **🌐 Interactive Cyber Network Particle Canvas**:
  - Real-time HTML5 canvas constellation simulating defensive network nodes with dynamic mouse proximity reactivity.

- **🔍 Expandable High-Resolution Portrait Lightbox**:
  - Clickable hero photo with a cyber HUD lightbox modal and backdrop blur.

- **📱 Scannable QR Codes**:
  - HUD cards at the bottom linking directly to official **LinkedIn** and **GitHub** profiles.

- **🚀 Free-Tier Deployment Ready**:
  - Designed specifically for **Render Web Service** free tier with zero external database costs (file-based SQLite with automatic database initialization and seeding on first run).

---

## 📂 Project Structure

```text
avinash_kumar/
├── app.py                  # Flask entrypoint, routes, admin auth, & /api/chat endpoint
├── models.py               # SQLAlchemy models (About, Experience, Skill, Project, etc.)
├── seed_data.py            # Automatic seed script with complete portfolio data
├── requirements.txt        # Python dependencies (Flask, SQLAlchemy, Gemini, Gunicorn)
├── Procfile                # Render process file (web: gunicorn app:app)
├── render.yaml             # Render Blueprint deployment configuration
├── .env.example            # Environment variable template
├── .gitignore              # Git ignore rules for virtualenv, .env, and SQLite files
├── LICENSE                 # MIT Open Source License
├── README.md               # Documentation & deployment guide
├── static/
│   ├── css/
│   │   ├── style.css       # Core "Dark Cyber" aesthetic & responsive styling
│   │   └── chat.css        # AVi AI Assistant floating widget styling
│   └── images/
│       ├── profile.jpg     # Professional portrait photo
│       ├── linkedin-qr.png # Scannable LinkedIn QR code
│       └── github-qr.png   # Scannable GitHub QR code
└── templates/
    ├── index.html          # Dynamic portfolio page with Jinja2 loops & Chat Widget
    ├── admin.html          # Admin CRUD management dashboard
    └── login.html          # Admin authentication screen
```

---

## 💻 Local Quickstart

### 1. Clone & Navigate
```bash
git clone https://github.com/Avinashkumar-cloud/portfolio.git avinash_kumar
cd avinash_kumar
```

### 2. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 3. Configure Environment Variables
Copy `.env.example` to `.env`:
```bash
# Windows PowerShell:
Copy-Item .env.example .env

# macOS / Linux:
cp .env.example .env
```

Configure the variables inside `.env`:
```ini
SECRET_KEY=your_random_secret_key
ADMIN_USER=admin
ADMIN_PASSWORD=admin123
GEMINI_API_KEY=your_free_api_key_from_google_ai_studio
PORT=5000
```
> *Tip: Obtain a free Gemini API key in 30 seconds from [Google AI Studio](https://aistudio.google.com/). If left blank, AVi will automatically use smart local database fallbacks.*

### 4. Run Application
```bash
python app.py
```
Open [http://localhost:5000](http://localhost:5000) in your browser!
- **Portfolio**: `http://localhost:5000/`
- **Admin Panel**: `http://localhost:5000/admin` (Username: `admin`, Password: `admin123` or your `.env` value)

---

## 🚀 Free Deployment Guide: Render Web Service

Deploying this portfolio on [Render](https://render.com/) takes less than 3 minutes on their **Free Web Service** plan.

### Step 1: Push Code to GitHub
```bash
git add .
git commit -m "Convert portfolio to dynamic Flask app with Gemini AI chatbot"
git branch -M main
git remote add origin https://github.com/Avinashkumar-cloud/<your-repo-name>.git
git push -u origin main
```

### Step 2: Create Web Service on Render
1. Sign in to [Render](https://render.com/) (free).
2. Click **New +** → **Web Service**.
3. Connect your GitHub account and select your `portfolio` repository.
4. Fill in the settings:
   - **Name**: `avinash-kumar-portfolio` (or your choice)
   - **Region**: Choose the closest region (e.g., Singapore or Frankfurt)
   - **Branch**: `main`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: `Free`

### Step 3: Add Environment Variables in Render Dashboard
Under **Environment Variables**, click **Add Environment Variable**:
| Key | Value | Notes |
|---|---|---|
| `SECRET_KEY` | *(generate a random string)* | Required for session security |
| `ADMIN_USER` | `admin` | Your desired admin username |
| `ADMIN_PASSWORD` | *(your strong password)* | Your desired admin password |
| `GEMINI_API_KEY` | *(your Google AI Studio key)* | Free from [Google AI Studio](https://aistudio.google.com/) |
| `FLASK_ENV` | `production` | Production mode |

### Step 4: Deploy & Verify
Click **Create Web Service**.
Render will:
1. Clone your repo.
2. Run `pip install -r requirements.txt`.
3. Start `gunicorn app:app`.
4. Automatically initialize the SQLite database and seed your full portfolio data.
5. Provide you with a live URL (e.g. `https://avinash-kumar-portfolio.onrender.com`).

---

## 📬 Contact & Connect

- **LinkedIn**: [linkedin.com/in/avinash-kumar-7a394b280](https://www.linkedin.com/in/avinash-kumar-7a394b280/)
- **GitHub**: [github.com/Avinashkumar-cloud](https://github.com/Avinashkumar-cloud)
- **Email**: [avinashkumar004004@gmail.com](mailto:avinashkumar004004@gmail.com)
- **Phone**: +91 8437237693
- **Location**: Talwara, Punjab, India

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
Feel free to use and adapt this template for your own developer or cybersecurity portfolio.
