from fastapi import FastAPI
from pydantic import BaseModel
import pickle
from pydantic import BaseModel, Field
from typing import Literal
import pandas as pd


#-------------------------------load model and encoders-----------------------------------
with open("/Users/pulkit/Documents/Product Portfolio/Churn Prediction using ML models/model/customer_churn_model.pkl", "rb") as f:
    saved = pickle.load(f)

model = saved["model"]
feature_names = saved["features_names"]

with open("/Users/pulkit/Documents/Product Portfolio/Churn Prediction using ML models/model/encoders.pkl", "rb") as f:
    encoder = pickle.load(f)


#-------------------------------schema-----------------------------------
class ChurnInput(BaseModel):
    gender: str = Field(..., examples=["Male", "Female"])
    SeniorCitizen: Literal[0, 1]
    Partner: str = Field(..., examples=["Yes", "No"])
    Dependents: str = Field(..., examples=["Yes", "No"])
    
    tenure: int = Field(..., ge=0)
    
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    
    MonthlyCharges: float = Field(..., ge=0)
    TotalCharges: float = Field(..., ge=0)




#create fastapi
app = FastAPI()

@app.get("/")
def home():
   return {'message' : 'Churn prediction API'}


@app.post("/predict")
def predict_churn(payload: ChurnInput):
    data_dict = payload.model_dump()
    df = pd.DataFrame([data_dict])

    for col, le in encoder.items():
        df[col] = le.transform(df[col])

    # Ensure correct column ordering
    df = pd.DataFrame(df, columns=feature_names)

    prediction = model.predict(df)[0]

    return { "churn_prediction": int(prediction) }