import os
import fitz  # PyMuPDF
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_text(pdf_path):
    document = fitz.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text


def analyze_pdf(pdf_path):

    text = extract_text(pdf_path)

    prompt = f"""
You are an expert research assistant.

Analyze this research paper.

Provide:

1. Executive Summary
2. Main Contributions
3. Methodology
4. Advantages
5. Limitations
6. Future Work

Research Paper:

{text[:12000]}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    result = analyze_pdf("170603762v7.pdf")

    print(result)