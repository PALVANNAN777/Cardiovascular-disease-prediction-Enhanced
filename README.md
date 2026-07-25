# 🫀 Cardiovascular Disease Prediction using Machine Learning and Generative AI

An intelligent web application that predicts the risk of cardiovascular disease using Machine Learning and generates a personalized health report using Google's Gemini AI.

The application accepts patient health parameters, predicts cardiovascular risk, explains the prediction in simple language, and allows users to download a professional PDF health report.

---

## 🚀 Features

- Machine Learning based cardiovascular risk prediction
- Model retrained from scratch using the Cardiovascular Disease Dataset with feature engineering (BMI calculation)
- Automatic BMI calculation from height and weight
- AI-generated personalized health report using Gemini API
- Professional PDF report download
- Clean and responsive web interface
- Flask backend
- Simple user-friendly inputs

---

## 🛠️ Technologies Used

- Python
- Flask
- Scikit-Learn
- NumPy
- Pandas
- Joblib
- ReportLab
- Google Gemini API
- Gemini 3.6 Flash
- HTML
- CSS

---

## 📂 Project Structure

```
Cardiovascular-disease-prediction-Enhanced/
│
├── model/
│   ├── cardio_model.pkl
│   └── scaler.pkl
│
├── screenshots/
│   ├── home.png
│   ├── prediction.png
│   ├── report.png
│   └── pdf.png
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── pdf_generator.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## 📊 Machine Learning Model

Dataset
- Cardiovascular Disease Dataset (Kaggle)
- Approximately 70,000 patient records
- Binary classification (Cardiovascular Disease: Yes / No)

Input Features

- Age
- Gender
- Height
- Weight
- BMI (Automatically Calculated)
- Systolic Blood Pressure
- Diastolic Blood Pressure
- Cholesterol
- Glucose
- Smoking
- Alcohol Consumption
- Physical Activity

Output

- High Cardiovascular Risk
- Low Cardiovascular Risk

Model Accuracy

Approximately **73%** on the testing dataset.

---

## 🤖 AI Health Report

After prediction, Google Gemini generates:

- Overall Health Assessment
- Reasons Behind Prediction
- Food Recommendations
- Lifestyle Improvements
- Exercise Suggestions
- Habits to Avoid
- Positive Conclusion

---

## 📄 PDF Report

Users can download a professionally formatted PDF containing:

- Patient Details
- Prediction Result
- AI Health Report

---

## ▶️ How to Run

### Clone Repository

```bash
git clone https://github.com/PALVANNAN777/Cardiovascular-disease-prediction-Enhanced.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create .env

```
GEMINI_API_KEY=YOUR_API_KEY
```

### Run

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

---

## 📸 Screenshots

screenshots/
    home.png
    prediction.png
    report.png
    pdf.png

## 📸 Screenshots

### Home Page

![Home Page](screenshots/home.png)

### Prediction Result

![Prediction Result](screenshots/prediction.png)

### AI Health Report

![AI Report](screenshots/report.png)

### PDF Report

![PDF Report](screenshots/pdf.png)
---

## 🎥 Demo

A demonstration video showing the complete workflow is available below:

https://drive.google.com/drive/folders/1j6i3jT5KNzbKYb0n1Laq4HUN3TJeOSws?dmr=1&ec=wgc-drive-globalnav-goto

The demo includes:

- Entering patient details
- Cardiovascular risk prediction
- AI-generated health report
- PDF report download
---

## 👨‍💻 Author

**Palvannan A**

B.E. Computer Science and Engineering

Panimalar Engineering College

---

## 📄 License

This project is intended for educational and research purposes.