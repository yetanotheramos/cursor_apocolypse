from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, black, white
from reportlab.pdfgen import canvas


output_path = Path(__file__).parents[2] / "output" / "pdf" / "project-log-template.pdf"
page_width, page_height = letter
margin = 54
content_width = page_width - margin * 2
field_height = 32

pdf = canvas.Canvas(str(output_path), pagesize=letter, pageCompression=1)
pdf.setTitle("Cursor APOCOLYPSE Project Log")
pdf.setAuthor("Cursor APOCOLYPSE")

# High-contrast title band matching the game's simple black-and-white style.
pdf.setFillColor(HexColor("#000000"))
pdf.rect(0, page_height - 112, page_width, 112, fill=1, stroke=0)
pdf.setFillColor(white)
pdf.setFont("Helvetica-Bold", 24)
pdf.drawString(margin, page_height - 58, "PROJECT LOG")
pdf.setFont("Helvetica", 10)
pdf.drawString(margin, page_height - 82, "CURSOR APOCOLYPSE  /  SESSION NOTES")

# Three unlabeled editable one-line fields for the user to label and fill.
for name, tooltip, field_y in (
    ("entry_line_1", "Project log line 1", 515),
    ("entry_line_2", "Project log line 2", 390),
    ("entry_line_3", "Project log line 3", 265),
):
    pdf.acroForm.textfield(
        name=name,
        tooltip=tooltip,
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
        borderColor=HexColor("#777777"),
        borderWidth=0.8,
        borderStyle="underlined",
        forceBorder=True,
    )

# Small footer, separated from the writing area.
pdf.setStrokeColor(HexColor("#D0D0D0"))
pdf.setLineWidth(0.6)
pdf.line(margin, 76, page_width - margin, 76)
pdf.setFillColor(HexColor("#666666"))
pdf.setFont("Helvetica", 8)
pdf.drawString(margin, 60, "CURSOR APOCOLYPSE  |  PROJECT LOG TEMPLATE")

pdf.showPage()
pdf.save()
print(output_path)
