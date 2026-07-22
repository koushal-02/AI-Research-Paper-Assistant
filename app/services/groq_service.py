import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_text(text):

    prompt = f"""
You are an expert AI Research Paper Reviewer.

Analyze the following research paper.

Return ONLY a valid JSON object.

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
- Do not include markdown.
- Do not include explanations.
- If information is unavailable, write "Not Available".
- Keep the summary around 150 words.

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
            "contributions": "",
            "methodology": "",
            "advantages": "",
            "limitations": "",
            "future_work": ""
        }


def chat_with_paper(text, question):

    prompt = f"""
You are an AI Research Assistant.

Answer ONLY using the uploaded research paper.

If the answer is not in the paper, reply:

"I couldn't find that information in the uploaded paper."

Research Paper:

{text[:25000]}

Question:

{question}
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