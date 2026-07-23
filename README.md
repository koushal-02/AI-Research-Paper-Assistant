# 📄 AI Research Paper Assistant

An AI-powered web application that analyzes research papers, generates concise summaries, answers user questions based on the uploaded paper, and creates downloadable PDF reports.

## 🚀 Live Demo

https://ai-research-paper-assistant-jrpk.onrender.com

---

## ✨ Features

- 📄 Upload research papers in PDF format
- 🤖 AI-generated executive summaries
- 💬 Interactive AI chat about the uploaded paper
- 📊 Paper statistics (pages, words, reading time)
- 📥 Download analysis as a PDF report
- 🎨 Clean and responsive user interface

---

## 🛠 Tech Stack

### Backend
- FastAPI
- Python

### Frontend
- HTML
- CSS
- JavaScript
- Jinja2 Templates

### AI
- Groq API
- GPT-OSS-120B

### PDF Processing
- PyMuPDF
- ReportLab

### Deployment
- Render

---

## 📂 Project Structure

```
AI-Research-Paper-Assistant
│
├── app/
│   ├── services/
│   ├── static/
│   ├── templates/
│   └── utils/
│
├── uploads/
├── reports/
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/koushal-02/AI-Research-Paper-Assistant.git
```

Move into the project

```bash
cd AI-Research-Paper-Assistant
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

### macOS/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=your_api_key_here
```

Run the application

```bash
uvicorn main:app --reload
```

Open

```
http://127.0.0.1:8000
```

---

## 📸 Screenshots

> Add screenshots of the Home page, Analysis Dashboard, AI Chat, and PDF Report here.

---

## 🔮 Future Improvements

- Chat history
- Multi-paper support
- Citation generation
- Dark mode
- Better PDF formatting

---

## 👨‍💻 Author

**Mahani Koushal Reddy**

GitHub:
https://github.com/koushal-02