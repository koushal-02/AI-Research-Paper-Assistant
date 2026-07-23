import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# ==========================
# PAPER ANALYSIS
# ==========================

def analyze_text(text):

    prompt = f"""
You are an expert AI Research Paper Reviewer.

Analyze the following research paper.

Return ONLY valid JSON.

Schema:

{{
    "title":"",
    "authors":"",
    "published":"",
    "summary":"",
    "contributions":"",
    "methodology":"",
    "advantages":"",
    "limitations":"",
    "future_work":""
}}

Rules:

- Return ONLY JSON.
- Do NOT use markdown.
- Do NOT add explanations.
- If information is unavailable, write "Not Available".
- Keep the summary around 150 words.
- Keep each field concise.

Research Paper:

{text[:25000]}
"""

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return json.loads(response.choices[0].message.content)

    except Exception as e:

        print("Groq Error:", e)

        return {
            "title": "Unknown",
            "authors": "Unknown",
            "published": "Unknown",
            "summary": "Failed to analyze the paper.",
            "contributions": "Not Available",
            "methodology": "Not Available",
            "advantages": "Not Available",
            "limitations": "Not Available",
            "future_work": "Not Available"
        }


# ==========================
# AI CHAT
# ==========================

def chat_with_paper(text, question):

    prompt = f"""
You are an expert AI Research Assistant.

You MUST answer ONLY using the uploaded research paper.

Rules:

- Never use outside knowledge.
- If the answer is missing from the paper, reply exactly:

I couldn't find that information in the uploaded paper.

If the answer exists, respond using Markdown.

Use this structure:

# 📌 Short Answer

Give a concise answer.

# 📖 Explanation

Explain clearly using the paper.

# ✅ Key Points

- Bullet point
- Bullet point
- Bullet point

# 💡 Simple Explanation

Explain the idea like you're teaching a university student.

Research Paper:

{text[:25000]}

Question:

{question}
"""

    try:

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

    except Exception as e:

        print("Groq Chat Error:", e)

        return "⚠️ Sorry, I couldn't answer your question right now."