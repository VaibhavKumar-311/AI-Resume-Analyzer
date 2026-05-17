from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.pagesizes import letter


def create_pdf_report(
    filename,
    analysis,
    questions
):

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        "AI Resume Analyzer Report",
        styles['Title']
    )

    elements.append(title)

    elements.append(
        Spacer(1, 20)
    )

    analysis_heading = Paragraph(
        "Resume Analysis",
        styles['Heading2']
    )

    elements.append(analysis_heading)

    analysis_para = Paragraph(
        analysis.replace('\n', '<br/>'),
        styles['BodyText']
    )

    elements.append(analysis_para)

    elements.append(
        Spacer(1, 20)
    )

    question_heading = Paragraph(
        "Interview Questions",
        styles['Heading2']
    )

    elements.append(question_heading)

    question_para = Paragraph(
        questions.replace('\n', '<br/>'),
        styles['BodyText']
    )

    elements.append(question_para)

    doc.build(elements)