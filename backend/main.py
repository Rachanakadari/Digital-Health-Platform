# backend/main.py
from fastapi import FastAPI, Request
from pydantic import BaseModel
from tensorflow.keras.models import load_model
import numpy as np
import mysql.connector
import requests

# Load trained model
model = load_model("model/model.h5")

# FastAPI instance
app = FastAPI()

# Define request body structure
class PatientData(BaseModel):
    name: str
    age: int
    weight: float
    symptoms: str

# Predict endpoint
@app.post("/predict")
async def predict(data: PatientData):
    try:
        # Prepare data for prediction (mock example with age + weight)
        input_data = np.array([[data.age, data.weight]])
        prediction = model.predict(input_data)[0][0]
        result = "High Risk" if prediction > 0.5 else "Low Risk"

        # Send prompt to Ollama + Gemma
        prompt = f"""
        Patient Details:
        Name: {data.name}
        Age: {data.age}
        Weight: {data.weight}
        Symptoms: {data.symptoms}
        Prediction: {result}

        Provide detailed health advice based on this information.
        """

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "gemma", "prompt": prompt}
        ).json()

        recommendation = response.get("response", "No recommendation.")

        # Store record in MySQL
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="your_password",  # Replace with your password
            database="health_db"
        )
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO patients (name, age, weight, symptoms, prediction, recommendation)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (data.name, data.age, data.weight, data.symptoms, result, recommendation))
        conn.commit()
        cursor.close()
        conn.close()

        return {"prediction": result, "recommendation": recommendation}
    
    except Exception as e:
        return {"error": str(e)}