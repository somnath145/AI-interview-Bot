# 🎤 AI-Powered Interview Bot

An AI-based interview practice application that simulates real HR interviews using **voice interaction**.

---

## 🚀 Why This Project?

Many students struggle with:
- Interview fear
- English speaking confidence
- Lack of real interview practice

This project solves that by providing a **real-time AI interviewer**.

---

## 🧠 Key Features

- 🗣️ Voice-based interview
- 🎧 Speech-to-Text using Web Speech API
- 🔊 Text-to-Speech using Edge-TTS
- 🤖 AI-generated HR questions
- ⏱️ Real-time interaction

---

## 🛠️ Tech Stack

### Backend
- Django (Python)

### AI / LLM
- Mistral (Ollama)
- LangChain (ChatOllama)

### Frontend
- HTML
- CSS
- JavaScript

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/somnath145/AI-interview-Bot.git
```
### 2️⃣ Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```
### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```
### 4️⃣ Run Ollama
```bash
ollama pull mistral
ollama run mistral
```
### 5️⃣ Start Django server
```bash
cd interview
python manage.py runserver
```
### Open browser:
```bash
http://127.0.0.1:8000/
```


















