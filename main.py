from fastapi import FastAPI
import joblib
import pandas as pd

# 1. Initialize FastAPI app
app = FastAPI(title="Salary Prediction AI API")

# 2. Load the saved ML model
model = joblib.load("salary_model.pkl")

@app.get("/")
def home():
    return {"message": "Welcome to the Salary Prediction AI API!"}

@app.get("/predict")
def predict_salary(experience: float):
    # Prepare input data for the model
    input_data = pd.DataFrame({"Experience": [experience]})
    
    # Make prediction
    prediction = model.predict(input_data)
    
    return {
        "years_of_experience": experience,
        "predicted_salary_lpa": round(float(prediction[0]), 2)
    }
