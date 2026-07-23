from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import darkblue
import os
from datetime import datetime


def clean_text(text):
    """Replace unsupported Unicode characters."""

    if text is None:
        return "Not Available"

    text = str(text)

    replacements = {
        "–": "-",
        "—": "-",
        "−": "-",
        "•": "•",
        "“": '"',
        "”": '"',
        "‘": "'",
        "’": "'",
        "\u00A0": " ",   # non-breaking space
        "\u200B": "",    # zero-width space
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text


def generate_pdf_report(analysis):

    os.makedirs("reports", exist_ok=True)

    filename = (
        f"reports/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    )

    doc = SimpleDocTemplate(
        filename,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = styles["Heading1"]
    title_style.alignment = TA_CENTER
    title_style.textColor = darkblue

    heading = styles["Heading2"]
    heading.textColor = darkblue

    normal = styles["BodyText"]

    story = []

    # Title
    story.append(
        Paragraph(
            "AI Research Paper Analysis",
            title_style
        )
    )

    story.append(Paragraph("<br/><br/>", normal))

    sections = [

        ("Title", analysis.get("title")),

        ("Authors", analysis.get("authors")),

        ("Published", analysis.get("published")),

        ("Executive Summary", analysis.get("summary")),

        ("Key Contributions", analysis.get("contributions")),

        ("Methodology", analysis.get("methodology")),

        ("Advantages", analysis.get("advantages")),

        ("Limitations", analysis.get("limitations")),

        ("Future Work", analysis.get("future_work")),

    ]

    for title, content in sections:

        story.append(
            Paragraph(
                clean_text(title),
                heading
            )
        )

        if isinstance(content, list):

            text = "<br/>".join(
                [
                    f"• {clean_text(item)}"
                    for item in content
                ]
            )

        else:

            text = clean_text(content)

        story.append(
            Paragraph(
                text,
                normal
            )
        )

        story.append(
            Paragraph(
                "<br/>",
                normal
            )
        )

    story.append(
        Paragraph(
            "<br/><br/>",
            normal
        )
    )

    story.append(
        Paragraph(
            f"Generated on {datetime.now().strftime('%d %B %Y %I:%M %p')}",
            normal,
        )
    )

    doc.build(story)

    return filename