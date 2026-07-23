from fastapi import FastAPI, UploadFile, File, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import FileResponse

import shutil
import os

from app.utils.pdf_reader import extract_text
from app.services.groq_service import analyze_text, chat_with_paper
from app.utils.pdf_generator import generate_pdf_report

app = FastAPI()

# ==========================
# Global Variables
# ==========================

CURRENT_PAPER = ""
CURRENT_ANALYSIS = None

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ==========================
# Static Files & Templates
# ==========================

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")


# ==========================
# Home Page
# ==========================

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# ==========================
# Upload & Analyze PDF
# ==========================

@app.post("/upload")
async def upload_pdf(
    request: Request,
    paper: UploadFile = File(...)
):

    global CURRENT_PAPER
    global CURRENT_ANALYSIS

    filepath = os.path.join(
        UPLOAD_FOLDER,
        paper.filename
    )

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(
            paper.file,
            buffer
        )

    # Extract text
    extracted_text = extract_text(filepath)

    # Save paper for chat
    CURRENT_PAPER = extracted_text

    # Generate AI analysis
    analysis = analyze_text(extracted_text)

    # Save analysis for PDF report
    CURRENT_ANALYSIS = analysis

    # Statistics
    pages = extracted_text.count("\f") + 1
    words = len(extracted_text.split())
    reading_time = max(1, words // 200)

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "analysis": analysis,
            "pages": pages,
            "words": words,
            "reading_time": reading_time
        }
    )


# ==========================
# AI Chat
# ==========================

@app.post("/chat")
async def chat(question: str = Form(...)):

    global CURRENT_PAPER

    if not CURRENT_PAPER:
        return {
            "answer": "Please upload a research paper first."
        }

    answer = chat_with_paper(
        CURRENT_PAPER,
        question
    )

    print("\n========== USER QUESTION ==========")
    print(question)

    print("\n========== AI RESPONSE ==========")
    print(answer)
    print("==================================\n")

    return {
        "answer": answer
    }


# ==========================
# Download PDF Report
# ==========================

@app.get("/download-report")
async def download_report():

    global CURRENT_ANALYSIS

    if CURRENT_ANALYSIS is None:
        return {
            "error": "No analysis available."
        }

    pdf_path = generate_pdf_report(
        CURRENT_ANALYSIS
    )

    return FileResponse(
        path=pdf_path,
        filename="AI_Research_Report.pdf",
        media_type="application/pdf"
    )