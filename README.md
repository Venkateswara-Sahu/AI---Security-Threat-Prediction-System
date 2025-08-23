# SafeSight AI: A Gen AI-Powered Workplace Safety & Compliance Agent

## ✨ Overview

SafeSight AI is a cutting-edge safety monitoring system designed to showcase modern, end-to-end AI workflows. The system uses real-time computer vision to detect PPE (Personal Protective Equipment) violations and triggers a **Generative AI Agent** built with **LangChain** and a **RAG (Retrieval-Augmented Generation) pipeline** to analyze the violation against a knowledge base of company safety manuals.

This project was specifically developed to align with the skills required for the **Gen AI Intern** role at **Coding Ninjas**, demonstrating a hands-on ability to build, prototype, and implement experimental GenAI workflows using Python and open-source tools.

**Core Technologies:** `Python`, `FastAPI`, `LangChain`, `RAG`, `AI Agents`, `LLMs (Google Gemini)`, `YOLOv8`, `Streamlit`, `Docker`, `PostgreSQL`, `Jenkins`.

---

## 🚀 Key Features

-   **Real-time Violation Detection**: Uses a YOLOv8 model to detect safety violations like `no_helmet` or `no_vest` from a live video stream.
-   **Gen AI Compliance Agent**: When a violation is detected, a **LangChain agent** is triggered.
-   **RAG Pipeline**: The agent uses a RAG pipeline to retrieve relevant protocols from a vector database (FAISS) containing the company's PDF safety manuals.
-   **Automated Formal Reporting**: The agent combines the violation data with the retrieved context and uses an **LLM (Gemini)** to generate a detailed, formal incident report.
-   **Full-Stack Application**: Includes a FastAPI backend, a PostgreSQL database, and a Streamlit frontend for monitoring incidents.
-   **DevOps Ready**: Fully containerized with Docker and includes a `Jenkinsfile` for CI/CD automation.

---

## 🧱 Architecture (Gen AI Workflow)

1.  **Detect**: `OpenCV` + `YOLOv8` capture and analyze the video feed.
2.  **Trigger**: A detected violation (e.g., 'no\_helmet') triggers the compliance agent.
3.  **Retrieve (RAG)**: The agent converts the violation into a query and searches the `FAISS` vector store to find relevant sections of the `safety_manual.pdf`.
4.  **Generate**: The agent sends the original violation data and the retrieved context to the **Gemini LLM** via a structured prompt.
5.  **Report**: The LLM generates a formal compliance report, which is saved to the database and displayed on the Streamlit dashboard.

---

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

## ⚙️ How to Run

### 1. Prerequisites
- Python 3.9+
- Docker & Docker Compose
- A Google AI (Gemini) API Key

### 2. Setup
Clone the repository and set up your environment variables.

```bash
git clone <your-repo-url>
cd SafeSight-AI
cp .env.example .env
````

### 3. Setup Environment Variables
Copy `.env.example` to `.env` and fill in your credentials:
```
APP_ENV=development
SECRET_KEY=your_secret_key
DB_URL=postgresql://user:password@localhost:5432/safesight
SMTP_USER=your_email@gmail.com
SMTP_PASS=your_gmail_app_password
```

### 4. Run with Docker
```bash
docker-compose up --build
```

### 5. Access the App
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

