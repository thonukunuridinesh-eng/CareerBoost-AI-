from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def simple_pdf(title: str, lines: list[str]) -> BytesIO:
    """Create a simple PDF and return it as memory buffer."""
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 60
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, title)

    y -= 40
    pdf.setFont("Helvetica", 11)

    for line in lines:
        if y < 60:
            pdf.showPage()
            y = height - 60
            pdf.setFont("Helvetica", 11)
        pdf.drawString(50, y, str(line)[:100])
        y -= 20

    pdf.save()
    buffer.seek(0)
    return buffer
