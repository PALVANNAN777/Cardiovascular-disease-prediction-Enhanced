from flask import Flask, render_template, request, send_file
import joblib
import numpy as np
import os

from dotenv import load_dotenv
from google import genai
from pdf_generator import generate_pdf


app = Flask(__name__)


# ==========================================================
# STORE LATEST REPORT
# ==========================================================

latest_report = {}


# ==========================================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================================

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# ==========================================================
# LOAD MODEL
# ==========================================================

model = joblib.load(
    "model/cardio_model.pkl"
)

scaler = joblib.load(
    "model/scaler.pkl"
)


# ==========================================================
# HOME PAGE
# ==========================================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ==========================================================
# PREDICTION
# ==========================================================

@app.route("/predict", methods=["POST"])
def predict():

    global latest_report

    try:

        # ==================================================
        # INPUTS
        # ==================================================

        age = int(
            request.form["age"]
        )

        gender = int(
            request.form["gender"]
        )

        height = float(
            request.form["height"]
        )

        weight = float(
            request.form["weight"]
        )


        # ==================================================
        # BMI
        # ==================================================

        bmi = weight / (
            (height / 100) ** 2
        )


        # ==================================================
        # BLOOD PRESSURE
        # ==================================================

        bp = request.form[
            "blood_pressure"
        ]


        try:

            ap_hi, ap_lo = map(
                int,
                bp.strip().split("/")
            )

        except ValueError:

            return (
                "Invalid Blood Pressure format. "
                "Please enter it as 120/80."
            )


        # ==================================================
        # OTHER INPUTS
        # ==================================================

        cholesterol = int(
            request.form["cholesterol"]
        )

        gluc = int(
            request.form["gluc"]
        )

        smoke = int(
            request.form["smoke"]
        )

        alco = int(
            request.form["alco"]
        )

        active = int(
            request.form["active"]
        )


        # ==================================================
        # FEATURES
        # ==================================================

        features = np.array([[
            age,
            gender,
            height,
            weight,
            bmi,
            ap_hi,
            ap_lo,
            cholesterol,
            gluc,
            smoke,
            alco,
            active
        ]])


        # ==================================================
        # SCALE FEATURES
        # ==================================================

        features = scaler.transform(
            features
        )


        # ==================================================
        # MODEL PREDICTION
        # ==================================================

        prediction = model.predict(
            features
        )[0]


        # ==================================================
        # RISK PROBABILITY
        # ==================================================

        risk_percentage = round(
            model.predict_proba(
                features
            )[0][1] * 100,
            1
        )


        # ==================================================
        # THREE-LEVEL RISK CLASSIFICATION
        # ==================================================

        if risk_percentage < 35:

            result = (
                "Low Cardiovascular Risk"
            )

            risk_level = "low"


        elif risk_percentage < 70:

            result = (
                "Medium Cardiovascular Risk"
            )

            risk_level = "medium"


        else:

            result = (
                "High Cardiovascular Risk"
            )

            risk_level = "high"


        # ==================================================
        # GEMINI PROMPT
        # ==================================================

        cholesterol_name = {

            1: "Normal",

            2: "Above Normal",

            3: "Well Above Normal"

        }[cholesterol]


        gluc_name = {

            1: "Normal",

            2: "Above Normal",

            3: "Well Above Normal"

        }[gluc]


        prompt = f"""
You are a senior cardiologist preparing a professional cardiovascular health report.

Patient Details:

Age: {age} years
Gender: {"Male" if gender == 0 else "Female"}

Height: {height} cm
Weight: {weight} kg
BMI: {bmi:.2f}

Blood Pressure:
Systolic = {ap_hi} mmHg
Diastolic = {ap_lo} mmHg

Cholesterol Level:
{cholesterol_name}

Glucose Level:
{gluc_name}

Smoking:
{"Yes" if smoke else "No"}

Alcohol Consumption:
{"Yes" if alco else "No"}

Physically Active:
{"Yes" if active else "No"}

Predicted Risk Level:
{result}

Estimated Risk Probability:
{risk_percentage}%

Generate a personalised cardiovascular health report.

IMPORTANT:

Do NOT write generic advice.

Every section MUST reference the patient's actual values.

Mention the patient's age, BMI, blood pressure, cholesterol,
glucose, smoking, alcohol consumption and physical activity
where relevant.

For example:

"At {age} years of age..."
"Your BMI of {bmi:.2f}..."
"Your blood pressure of {ap_hi}/{ap_lo} mmHg..."
"Your cholesterol level is {cholesterol_name}..."
"Your glucose level is {gluc_name}..."

Return ONLY valid HTML.

Use EXACTLY these sections:

<h3>Overall Assessment</h3>
<p>...</p>

<h3>Why this Prediction?</h3>
<p>...</p>

<h3>Foods to Include</h3>
<ul>
<li>...</li>
</ul>

<h3>Foods to Reduce</h3>
<ul>
<li>...</li>
</ul>

<h3>Exercise Recommendations</h3>
<ul>
<li>...</li>
</ul>

<h3>Lifestyle Recommendations</h3>
<ul>
<li>...</li>
</ul>

<h3>Future Risk</h3>
<p>...</p>

<h3>Final Recommendation</h3>
<p>...</p>

Rules:

Use professional but easy English.

Mention the patient's measurements naturally.

Keep the report around 400-500 words.

Do not use markdown.

Do not use triple backticks.

Return ONLY HTML.
"""


        # ==================================================
        # GEMINI RESPONSE
        # ==================================================

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )


        ai_report = response.text.strip()


        # ==================================================
        # SAVE REPORT
        # ==================================================

        latest_report = {

            "patient_data": {

                "age": age,

                "gender":
                    "Male"
                    if gender == 0
                    else "Female",

                "height": height,

                "weight": weight,

                "bmi": bmi,

                "blood_pressure":
                    f"{ap_hi}/{ap_lo}",

                "ap_hi": ap_hi,

                "ap_lo": ap_lo,

                "cholesterol":
                    cholesterol_name,

                "gluc":
                    gluc_name,

                "smoke":
                    "Yes" if smoke else "No",

                "alco":
                    "Yes" if alco else "No",

                "active":
                    "Yes" if active else "No"

            },

            "prediction":
                result,

            "risk_percentage":
                risk_percentage,

            "risk_level":
                risk_level,

            "ai_report":
                ai_report

        }


        # ==================================================
        # RETURN PAGE
        # ==================================================

        return render_template(

            "index.html",

            prediction_text=result,

            ai_report=ai_report,

            bmi=round(
                bmi,
                2
            ),

            risk_percentage=
                risk_percentage,

            risk_level=
                risk_level,

            patient=
                latest_report[
                    "patient_data"
                ]

        )


    except Exception as e:

        return f"Error: {str(e)}"


# ==========================================================
# DOWNLOAD PDF
# ==========================================================

@app.route("/download")
def download():

    if not latest_report:

        return (
            "No report generated yet."
        )


    filename = os.path.join(

        app.root_path,

        "Cardiovascular_Report.pdf"

    )


    generate_pdf(

        filename,

        latest_report[
            "patient_data"
        ],

        latest_report[
            "prediction"
        ],

        latest_report[
            "ai_report"
        ]

    )


    return send_file(

        filename,

        as_attachment=True,

        download_name=
            "Cardiovascular_Report.pdf"

    )


# ==========================================================
# RUN APP
# ==========================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )