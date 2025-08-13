# SafeSight AI - Security Threat Prediction System

## 📌 Overview
SafeSight AI is an advanced security threat prediction system that uses AI-driven analytics to detect anomalies in surveillance data, predict potential threats, and send real-time alerts to security teams.  
The system is built using **FastAPI (Backend)**, **React (Frontend)**, and **ML models** for threat classification.

## 🚀 Features
- AI-powered threat detection
- Real-time alerts via email/SMS
- Role-Based Access Control (RBAC)
- Dashboard for live monitoring
- Dockerized deployment
- CI/CD with Jenkins

## 🛠 Tech Stack
### Backend:
- Python 3.11
- FastAPI
- PostgreSQL / MySQL
- SQLAlchemy
- JWT Authentication

### Frontend:
- React.js
- TailwindCSS
- Axios

### DevOps:
- Docker & Docker Compose
- Jenkins (CI/CD)
- GitHub Actions
- Nginx

## 📂 Project Structure
SafeSightAI/
│── backend/ # FastAPI app
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│── frontend/ # React frontend
│── docker-compose.yml
│── Jenkinsfile
│── .env.example
│── README.md

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/SafeSightAI.git
cd SafeSightAI
```

### 2️⃣ Setup Environment Variables
Copy `.env.example` to `.env` and fill in your credentials:
```
APP_ENV=development
SECRET_KEY=your_secret_key
DB_URL=postgresql://user:password@localhost:5432/safesight
SMTP_USER=your_email@gmail.com
SMTP_PASS=your_gmail_app_password
```

### 3️⃣ Run with Docker
```bash
docker-compose up --build
```

### 4️⃣ Access the App
- Backend API: http://localhost:8000/docs
- Frontend: http://localhost:3000

## 🧪 Running Tests
```bash
cd backend
pytest
```

## 📦 CI/CD Pipeline
The project includes a Jenkinsfile for:
- Checking out code
- Running backend unit tests
- Building Docker images

## 🔒 Security Notes
- Do not commit `.env` to GitHub.
- Use Jenkins credentials instead of plain `.env` in production.
- Regularly rotate your API keys and secrets.

---

