from fastapi import FastAPI, UploadFile, File, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import shutil
import os

from app.utils.pdf_reader import extract_text
from app.services.groq_service import analyze_text, chat_with_paper

app = FastAPI()

# Store the currently uploaded paper
CURRENT_PAPER = ""

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/upload")
async def upload_pdf(
    request: Request,
    paper: UploadFile = File(...)
):

    global CURRENT_PAPER

    filepath = os.path.join(
        UPLOAD_FOLDER,
        paper.filename
    )

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(
            paper.file,
            buffer
        )

    extracted_text = extract_text(filepath)

    # Store the uploaded paper text
    CURRENT_PAPER = extracted_text

    analysis = analyze_text(extracted_text)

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

    return {
        "answer": answer
    }