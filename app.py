from flask import Flask, render_template, request, send_file
import joblib
import numpy as np
import os

from dotenv import load_dotenv
from google import genai
from pdf_generator import generate_pdf

app = Flask(__name__)

# ---------------- STORE LATEST REPORT ----------------
latest_report = {}

# ---------------- LOAD ENVIRONMENT VARIABLES ----------------
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ---------------- LOAD MODEL ----------------
model = joblib.load("model/cardio_model.pkl")
scaler = joblib.load("model/scaler.pkl")


# ---------------- HOME PAGE ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- PREDICTION ----------------
@app.route("/predict", methods=["POST"])
def predict():

    global latest_report

    try:

        # ---------------- INPUTS ----------------
        age = int(request.form["age"])
        gender = int(request.form["gender"])
        height = float(request.form["height"])
        weight = float(request.form["weight"])

        bmi = weight / ((height / 100) ** 2)

        ap_hi = int(request.form["ap_hi"])
        ap_lo = int(request.form["ap_lo"])

        cholesterol = int(request.form["cholesterol"])
        gluc = int(request.form["gluc"])

        smoke = int(request.form["smoke"])
        alco = int(request.form["alco"])
        active = int(request.form["active"])

        # ---------------- FEATURES ----------------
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

        # ---------------- SCALE FEATURES ----------------
        features = scaler.transform(features)

        # ---------------- MODEL PREDICTION ----------------
        prediction = model.predict(features)[0]

        if prediction == 1:
            result = " High Cardiovascular Risk "
        else:
            result = " Low Cardiovascular Risk "

        # ---------------- GEMINI PROMPT ----------------
        prompt = f"""
You are an experienced cardiologist.

Generate a professional cardiovascular health report of approximately 12 to 15 lines.

Patient Details:

Age: {age} years
Gender: {"Male" if gender == 0 else "Female"}

Height: {height} cm
Weight: {weight} kg
BMI: {bmi:.2f}

Blood Pressure:
Systolic = {ap_hi}
Diastolic = {ap_lo}

Cholesterol Level: {cholesterol}
Glucose Level: {gluc}

Smoking: {"Yes" if smoke else "No"}
Alcohol Consumption: {"Yes" if alco else "No"}
Physically Active: {"Yes" if active else "No"}

Prediction:
{result}

Write the report in simple and easy-to-understand English.

Include:

1. Overall cardiovascular health assessment.
2. Possible reasons behind this prediction.
3. Healthy food recommendations.
4. Lifestyle improvements.
5. Exercise recommendations.
6. Habits to avoid.
7. A positive concluding recommendation.

Do not mention AI.
Do not mention that this is not medical advice.
Do not use markdown.
"""

        # ---------------- GEMINI RESPONSE ----------------
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        ai_report = response.text

        # ---------------- SAVE REPORT ----------------
        latest_report = {

            "patient_data": {

                "age": age,

                "gender": "Male" if gender == 0 else "Female",

                "height": height,

                "weight": weight,

                "bmi": bmi,

                "ap_hi": ap_hi,

                "ap_lo": ap_lo,

                "cholesterol": {
                    1: "Normal",
                    2: "Above Normal",
                    3: "Well Above Normal"
                }[cholesterol],

                "gluc": {
                    1: "Normal",
                    2: "Above Normal",
                    3: "Well Above Normal"
                }[gluc],

                "smoke": "Yes" if smoke else "No",

                "alco": "Yes" if alco else "No",

                "active": "Yes" if active else "No"

            },

            "prediction": result,

            "ai_report": ai_report

        }

        # ---------------- RETURN PAGE ----------------
        return render_template(
            "index.html",
            prediction_text=result,
            ai_report=ai_report
        )

    except Exception as e:
        return f"Error: {str(e)}"


# ---------------- DOWNLOAD PDF ----------------
@app.route("/download")
def download():

    if not latest_report:
        return "No report generated yet."

    filename = os.path.join(
        app.root_path,
        "Cardiovascular_Report.pdf"
    )

    generate_pdf(
        filename,
        latest_report["patient_data"],
        latest_report["prediction"],
        latest_report["ai_report"]
    )

    return send_file(
        filename,
        as_attachment=True,
        download_name="Cardiovascular_Report.pdf"
    )


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)