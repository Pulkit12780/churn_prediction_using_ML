**A simple and production-ready API built using FastAPI to serve machine learning models.**

This project includes:

1.A trained ML model stored in the models/ folder

2. A main.py FastAPI server

3. A clean environment setup using requirements.txt


**How to test?**

Clone the repo and run 'pip install -r requirements.txt'

uvicorn main:app --reload


Sample example:
{
  "gender": "Female",
  "SeniorCitizen": 0,
  "Partner": "Yes",
  "Dependents": "No",
  "tenure": 12,
  "PhoneService": "Yes",
  "MultipleLines": "No",
  "InternetService": "Fiber optic",
  "OnlineSecurity": "No",
  "OnlineBackup": "No",
  "DeviceProtection": "No",
  "TechSupport": "No",
  "StreamingTV": "Yes",
  "StreamingMovies": "No",
  "Contract": "Month-to-month",
  "PaperlessBilling": "Yes",
  "PaymentMethod": "Electronic check",
  "MonthlyCharges": 75.9,
  "TotalCharges": 1500.4
}



Expected output:
{
  "churn_prediction": 1
}
