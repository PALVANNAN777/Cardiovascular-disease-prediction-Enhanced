from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import darkblue

import os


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

    story.append(Spacer(1, 20))

    # ----------------------------------------------------
    # PREDICTION
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Prediction Result</b>", heading_style)
    )

    story.append(
        Paragraph(prediction, normal_style)
    )

    story.append(Spacer(1, 15))

    # ----------------------------------------------------
    # PATIENT DETAILS
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>Patient Details</b>", heading_style)
    )

    story.append(
        Paragraph(f"<b>Age:</b> {patient_data['age']} Years", normal_style)
    )

    story.append(
        Paragraph(f"<b>Gender:</b> {patient_data['gender']}", normal_style)
    )

    story.append(
        Paragraph(f"<b>Height:</b> {patient_data['height']} cm", normal_style)
    )

    story.append(
        Paragraph(f"<b>Weight:</b> {patient_data['weight']} kg", normal_style)
    )

    story.append(
        Paragraph(f"<b>BMI:</b> {patient_data['bmi']:.2f}", normal_style)
    )

    story.append(
        Paragraph(
            f"<b>Blood Pressure:</b> {patient_data['ap_hi']} / {patient_data['ap_lo']} mmHg",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Cholesterol Level:</b> {patient_data['cholesterol']}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Glucose Level:</b> {patient_data['gluc']}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Smoking:</b> {patient_data['smoke']}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Alcohol:</b> {patient_data['alco']}",
            normal_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Physically Active:</b> {patient_data['active']}",
            normal_style
        )
    )

    story.append(Spacer(1, 20))

    # ----------------------------------------------------
    # AI REPORT
    # ----------------------------------------------------

    story.append(
        Paragraph("<b>AI Health Report</b>", heading_style)
    )

    paragraphs = ai_report.split("\n")

    for line in paragraphs:

        if line.strip():

            story.append(
                Paragraph(line.strip(), normal_style)
            )

    story.append(Spacer(1, 25))

    # ----------------------------------------------------
    # FOOTER
    # ----------------------------------------------------

    story.append(
        Paragraph(
            "<i>Generated using the Cardiovascular Disease Prediction System.</i>",
            normal_style
        )
    )

    doc.build(story)

    return filename