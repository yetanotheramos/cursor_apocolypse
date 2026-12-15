import html
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from pypdf import PdfReader
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
)


root = Path(__file__).parents[2]
output_path = root / "output" / "pdf" / "project-log-template.pdf"
transcript_path = Path(__file__).with_name("chat_transcript_all.json")
page_width, page_height = letter
margin = 54
content_width = page_width - margin * 2
field_height = 32

with transcript_path.open("r", encoding="utf-8") as stream:
    messages = json.load(stream)


def draw_log_page(canvas, doc):
    canvas.saveState()
    canvas.setTitle("Cursor APOCOLYPSE Project Log and Conversation Archive")
    canvas.setAuthor("Cursor APOCOLYPSE")

    canvas.setFillColor(HexColor("#000000"))
    canvas.rect(0, page_height - 112, page_width, 112, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Helvetica-Bold", 24)
    canvas.drawString(margin, page_height - 58, "PROJECT LOG")
    canvas.setFont("Helvetica", 10)
    canvas.drawString(margin, page_height - 82, "CURSOR APOCOLYPSE  /  SESSION NOTES")

    for index, field_y in enumerate((515, 390, 265), start=1):
        canvas.acroForm.textfield(
            name=f"entry_line_{index}",
            tooltip=f"Project log line {index}",
            x=margin,
            y=field_y,
            width=content_width,
            height=field_height,
            value="",
            maxlen=160,
            fontName="Helvetica",
            fontSize=11,
            textColor=black,
            fillColor=white,
            borderColor=white,
            borderWidth=0,
            borderStyle="solid",
            forceBorder=False,
        )
        canvas.setStrokeColor(HexColor("#777777"))
        canvas.setLineWidth(0.8)
        canvas.line(margin, field_y - 1, margin + content_width, field_y - 1)

    canvas.setStrokeColor(HexColor("#D0D0D0"))
    canvas.setLineWidth(0.6)
    canvas.line(margin, 76, page_width - margin, 76)
    canvas.setFillColor(HexColor("#666666"))
    canvas.setFont("Helvetica", 8)
    canvas.drawString(margin, 60, "CURSOR APOCOLYPSE  |  PROJECT LOG TEMPLATE")
    canvas.restoreState()


def draw_transcript_page(canvas, doc):
    draw_archive_header(canvas, "CONVERSATION HISTORY", "CHATGPT AND CODEX MESSAGES IN CHRONOLOGICAL ORDER")
    canvas.restoreState()


def draw_summary_page(canvas, doc):
    draw_archive_header(canvas, "ASSISTANT RESPONSE SUMMARY", "HIGH-LEVEL OVERVIEW OF HOW THE ASSISTANTS HELPED")
    canvas.restoreState()


def draw_archive_header(canvas, title, subtitle):
    canvas.saveState()
    canvas.setFillColor(HexColor("#000000"))
    canvas.rect(0, page_height - 112, page_width, 112, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Helvetica-Bold", 18 if len(title) > 24 else 20)
    canvas.drawString(margin, page_height - 55, title)
    canvas.setFont("Helvetica", 9)
    canvas.drawString(margin, page_height - 79, subtitle)

    canvas.setStrokeColor(HexColor("#D0D0D0"))
    canvas.setLineWidth(0.6)
    canvas.line(margin, 48, page_width - margin, 48)
    canvas.setFillColor(HexColor("#666666"))
    canvas.setFont("Helvetica", 8)
    canvas.drawString(margin, 32, "CURSOR APOCOLYPSE  |  CHAT ARCHIVE")
    canvas.drawRightString(page_width - margin, 32, f"PAGE {doc.page}")


doc = BaseDocTemplate(
    str(output_path),
    pagesize=letter,
    leftMargin=0,
    rightMargin=0,
    topMargin=0,
    bottomMargin=0,
    title="Cursor APOCOLYPSE Project Log and Conversation Archive",
    author="Cursor APOCOLYPSE",
)
first_frame = Frame(
    0,
    0,
    page_width,
    page_height,
    leftPadding=0,
    rightPadding=0,
    topPadding=0,
    bottomPadding=0,
    id="log-frame",
)
archive_frame = Frame(
    margin,
    64,
    content_width,
    page_height - 162,
    leftPadding=0,
    rightPadding=0,
    topPadding=0,
    bottomPadding=0,
    id="archive-frame",
)
doc.addPageTemplates(
    [
        PageTemplate(id="log", frames=[first_frame], onPage=draw_log_page),
        PageTemplate(id="transcript", frames=[archive_frame], onPage=draw_transcript_page),
        PageTemplate(id="summary", frames=[archive_frame], onPage=draw_summary_page),
    ]
)

role_style = ParagraphStyle(
    "ChatRole",
    fontName="Helvetica-Bold",
    fontSize=8.2,
    leading=10,
    textColor=HexColor("#333333"),
    spaceBefore=7,
    spaceAfter=3,
)
body_style = ParagraphStyle(
    "ChatBody",
    fontName="Helvetica",
    fontSize=7.8,
    leading=10,
    textColor=black,
    splitLongWords=1,
    allowWidows=0,
    allowOrphans=0,
)
summary_heading_style = ParagraphStyle(
    "SummaryHeading",
    fontName="Helvetica-Bold",
    fontSize=12,
    leading=15,
    textColor=black,
    spaceBefore=8,
    spaceAfter=4,
)
summary_body_style = ParagraphStyle(
    "SummaryBody",
    fontName="Helvetica",
    fontSize=10,
    leading=14,
    textColor=black,
    spaceAfter=8,
)

story = [NextPageTemplate("transcript"), PageBreak()]
mountain = ZoneInfo("America/Denver")
for message in messages:
    timestamp = datetime.fromtimestamp(message["time"], mountain).strftime("%b %d, %Y %I:%M %p MT")
    meta = f"{timestamp}  |  {message['source']} - {message['chat']}  |  {message['role'].upper()}"
    story.append(Paragraph(html.escape(meta), role_style))

    body = message["text"]
    body = body.replace("\r\n", "\n").replace("\r", "\n")
    body = body.replace("’", "'").replace("‘", "'")
    body = body.replace("“", '"').replace("”", '"')
    body = body.replace("—", "-").replace("–", "-").replace("→", "->")
    body = body.replace("•", "*")
    body = body.replace("\n", "<br/>")
    body = html.escape(body, quote=False).replace("&lt;br/&gt;", "<br/>")
    story.append(Paragraph(body, body_style))
    story.append(Spacer(1, 2))

story.extend(
    [
        NextPageTemplate("summary"),
        PageBreak(),
        Paragraph("How the assistants responded", summary_heading_style),
        Paragraph(
            "The assistants helped turn the Cursor APOCALYPSE idea into a small, browser-based project. "
            "They organized the feature requirements and milestones, drafted project guidance and plans, "
            "and then supported development one milestone at a time.",
            summary_body_style,
        ),
        Paragraph("Project planning and implementation", summary_heading_style),
        Paragraph(
            "They explained how to start with Codex and a project folder, helped structure the requirements, "
            "ideas, plan, and roadmap, and built the game in the requested steps. They adapted the game to "
            "the simple black-and-white style, changed its display name to Cursor APOCOLYPSE, and added a "
            "purely visual cube-dissolve effect when cubes collide.",
            summary_body_style,
        ),
        Paragraph("Beginner learning and user control", summary_heading_style),
        Paragraph(
            "They explained the code and how the app reacts to clicks and cursor movement, showed where to "
            "look when the user wanted to make a color change independently, answered beginner questions "
            "about JavaScript and separate HTML/CSS/JavaScript files, and created short quizzes about code "
            "that had already been explained.",
            summary_body_style,
        ),
        Paragraph("Documents and chat navigation", summary_heading_style),
        Paragraph(
            "They answered questions about finding and reopening chats, created an editable project-log PDF "
            "with three unlabeled blank lines, and then assembled the accessible ChatGPT and Codex chat "
            "messages into this chronological archive. The assistants generally responded with step-by-step "
            "guidance, beginner-friendly explanations, and revisions based on the user's corrections.",
            summary_body_style,
        ),
    ]
)

doc.build(story)

reader = PdfReader(str(output_path))
fields = reader.get_fields() or {}
expected_fields = {"entry_line_1", "entry_line_2", "entry_line_3"}
if len(reader.pages) < 3 or set(fields) != expected_fields:
    raise RuntimeError("The archive or the three project-log fields are missing.")
if any(fields[name].get("/V") not in (None, "") for name in expected_fields):
    raise RuntimeError("A project-log field is not blank.")
widgets = [
    annot.get_object()
    for annot in reader.pages[0].get("/Annots", [])
    if annot.get_object().get("/Subtype") == "/Widget"
]
if len(widgets) != 3:
    raise RuntimeError("The project log page does not have exactly three editable lines.")
if "CONVERSATION HISTORY" not in (reader.pages[1].extract_text() or ""):
    raise RuntimeError("The chronological archive did not start after the log page.")
if "ASSISTANT RESPONSE SUMMARY" not in (reader.pages[-1].extract_text() or ""):
    raise RuntimeError("The assistant response summary is not at the end of the PDF.")
print(f"Created {output_path} with {len(reader.pages)} pages and {len(messages)} messages from 6 chats.")
