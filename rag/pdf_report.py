from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf_report(
    analysis_data,
    match_score,
    matched_skills,
    missing_skills,
    required_skills,
    skill_categories
):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#2563eb"),
        alignment=TA_CENTER,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#1e40af"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    # Report title
    story.append(
        Paragraph("AI RESUME ANALYSIS REPORT", title_style)
    )

    story.append(Spacer(1, 10))

    # Matching score
    score = match_score.get("score", 0)

    score_data = [
        ["Resume Matching Score", f"{score}%"]
    ]

    score_table = Table(
        score_data,
        colWidths=[350, 120]
    )

    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#dbeafe")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#1e40af")),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 13),
        ("ALIGN", (1, 0), (1, 0), "CENTER"),
        ("PADDING", (0, 0), (-1, -1), 12)
    ]))

    story.append(score_table)

    # Helper function for sections
    def add_section(title, content):

        story.append(Paragraph(escape(title), heading_style))

        story.append(
            Paragraph(escape(str(content)), normal_style)
        )

        story.append(Spacer(1, 8))

    # Helper function for lists
    def add_list_section(title, items):

        story.append(Paragraph(escape(title), heading_style))

        if items:
            for item in items:
                story.append(
                    Paragraph(
                        "&#8226; " + escape(str(item)),
                        normal_style
                    )
                )
                story.append(Spacer(1, 4))
        else:
            story.append(
                Paragraph("No information available.", normal_style)
            )

        story.append(Spacer(1, 8))

    # AI feedback sections
    add_section(
        "1. Resume Summary",
        analysis_data.get("resume_summary", "Not available")
    )

    add_list_section(
        "2. Resume Strengths",
        analysis_data.get("resume_strengths", [])
    )

    add_list_section(
        "3. Resume Weaknesses",
        analysis_data.get("resume_weaknesses", [])
    )

    add_list_section(
        "4. Matching Skills",
        matched_skills
    )

    add_list_section(
        "5. Skills Not Found",
        missing_skills
    )

    add_list_section(
        "6. Improvement Suggestions",
        analysis_data.get("improvement_suggestions", [])
    )

    add_section(
        "7. Overall Assessment",
        analysis_data.get("overall_assessment", "Not available")
    )

    # Required skills
    add_list_section(
        "8. Required Skills",
        required_skills
    )

    # Skill category analysis
    story.append(
        Paragraph("9. Skill Category Analysis", heading_style)
    )

    category_data = [
        ["Category", "Required", "Matched", "Score"]
    ]

    for category, details in skill_categories.items():

        category_data.append([
            category,
            len(details.get("required", [])),
            len(details.get("matched", [])),
            f"{details.get('score', 0)}%"
        ])

    if len(category_data) > 1:

        category_table = Table(
            category_data,
            repeatRows=1
        )

        category_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563eb")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (1, 1), (-1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 8)
        ]))

        story.append(category_table)

    else:
        story.append(
            Paragraph("No category information available.", normal_style)
        )

    # Generate PDF
    document.build(story)

    buffer.seek(0)

    return buffer