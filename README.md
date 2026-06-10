# Ai-based-teaching-evaluation-system

An AI-powered backend system that simulates student behavior in different learning modes and evaluates teacher interactions using LLMs (Groq API with LLaMA 3).

---

## 🚀 Features

- 🎓 Simulated AI student with different learning personalities:
  - Beginner (confused, asks simple doubts)
  - Curious (asks "why" and deeper questions)
  - Average (low confidence, short responses)

-  Interactive chat between teacher and AI student
-  Automatic evaluation of teaching quality
-  LLM-powered responses using Groq API (LLaMA 3.1)
-  Secure API key handling using environment variables
-  CORS-enabled backend for frontend integration

---

##  Project Idea

This system is designed to help evaluate teaching effectiveness by simulating different types of students. Teachers interact with an AI student, and the system analyzes communication quality, engagement, and clarity.

---

## ⚙️ Tech Stack

- Python 
- FastAPI 
- Pydantic 
- Groq API (LLaMA 3) 
- JavaScript frontend (basic HTML integration)
- dotenv for environment management


## 📁 Project Structure


teacher_evaluation system/
│
├── main.py # FastAPI backend
├── config.py # Groq client setup
├── index.html # Frontend UI
├── main_new.py # Additional backend logic
├── .gitignore
├── .env (not included)
└── README.md
---

## 🔑 Environment Variables

Create a `.env` file in the root directory:


GROQ_API_KEY=your_api_key_here


---

## ▶️ How to Run

### 1. Clone repository
```bash
git clone https://github.com/your-username/teacher-evaluation-system.git
cd teacher-evaluation-system
2. Install dependencies
pip install fastapi uvicorn groq python-dotenv
3. Run server
uvicorn main:app --reload
4. Open in browser
http://127.0.0.1:8000




