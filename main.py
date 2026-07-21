from fastapi import FastAPI, Request, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import shutil
import os

from app.utils.pdf_reader import extract_text

app = FastAPI()

# Upload folder
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Serve static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")


# ---------------- HOME PAGE ----------------
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# ---------------- UPLOAD PDF ----------------
@app.post("/upload")
async def upload_paper(request: Request, paper: UploadFile = File(...)):

    # Create the file path
    filepath = os.path.join(UPLOAD_FOLDER, paper.filename)

    # Save the uploaded PDF
    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(paper.file, buffer)

    # Extract text from PDF
    extracted_text = extract_text(filepath)

    # Show result page
    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "filename": paper.filename,
            "text": extracted_text
        }
    )