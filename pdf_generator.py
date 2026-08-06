from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import darkblue
from datetime import datetime
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
from reportlab.platypus import HRFlowable


def generate_pdf(filename, patient_data, prediction, ai_report):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    title_style = styles["Heading1"]
    title_style.alignment = TA_CENTER
    title_style.textColor = darkblue

    heading_style = styles["Heading2"]

    normal_style = styles["BodyText"]

    story = []

    # ----------------------------------------------------
    # TITLE
    # ----------------------------------------------------

    story.append(
        Paragraph("Cardiovascular Disease Prediction Report", title_style)
    )
    story.append(Spacer(1, 10))

    story.append(
    Paragraph(
        f"<b>Generated:</b> {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
        normal_style
    )
    )
    story.append(Spacer(1, 20))

    # ----------------------------------------------------
    # PREDICTION
    # ----------------------------------------------------

    story.append(
        Paragraph(
                "<font color='#0d6efd'><b>Prediction Result</b></font>",
            heading_style
        )
    )

    prediction_color = "green"

    if "High" in prediction:
        prediction_color = "red"

    story.append(
        Paragraph(
            f"<font color='{prediction_color}' size='15'><b>{prediction}</b></font>",
            normal_style
        )
    )

    story.append(Spacer(1, 15))

    story.append(HRFlowable())
    story.append(Spacer(1,12))

    # ----------------------------------------------------
    # PATIENT DETAILS
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Patient Details</b>", heading_style)
    )

    patient_table = [

            ["Age", f"{patient_data['age']} Years"],

            ["Gender", patient_data["gender"]],

            ["Height", f"{patient_data['height']} cm"],

            ["Weight", f"{patient_data['weight']} kg"],

            ["BMI", f"{patient_data['bmi']:.2f}"],

            ["Blood Pressure",
            f"{patient_data['ap_hi']}/{patient_data['ap_lo']} mmHg"],

            ["Cholesterol", patient_data["cholesterol"]],

            ["Glucose", patient_data["gluc"]],

            ["Smoking", patient_data["smoke"]],

            ["Alcohol", patient_data["alco"]],

            ["Physically Active", patient_data["active"]]

        ]

    table = Table(patient_table, colWidths=[180, 220])

    table.setStyle(TableStyle([

        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),

        ('BACKGROUND',(0,0),(0,-1),colors.HexColor("#D6EAF8")),

        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),

        ('BOTTOMPADDING', (0,0), (-1,-1), 8),

        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),

    ]))
    

    story.append(table)

    story.append(Spacer(1, 20))

    # ----------------------------------------------------
    # AI REPORT
    # ----------------------------------------------------

    story.append(HRFlowable())
    story.append(Spacer(1,12))

    story.append(
        Paragraph("<b>AI Health Report</b>", heading_style)
    )

    paragraphs = ai_report.replace("\r", "").split("\n")

    for line in paragraphs:

        line = line.strip()

        if not line:
            continue

        story.append(
            Paragraph(line, normal_style)
        )

        story.append(Spacer(1,5))

    # ----------------------------------------------------
    # FOOTER
    # ----------------------------------------------------

    story.append(HRFlowable())

    story.append(Spacer(1,12))

    story.append(
        Paragraph(
            "<font color='grey'><i>"
            "Generated using the Cardiovascular Disease Prediction System<br/>"
            "Version 1.0"
            "</i></font>",
            normal_style
        )
    )

    doc.build(story)

    return filename