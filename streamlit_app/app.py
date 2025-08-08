import streamlit as st
import requests

API = "http://localhost:8000"

st.title("🏥 Intelligent Digital Health Platform")

age = st.number_input("Age", value=40)
weight = st.number_input("Weight (kg)", value=70.0)
height = st.number_input("Height (cm)", value=170.0)
systolic = st.number_input("Systolic BP", value=120)
diastolic = st.number_input("Diastolic BP", value=80)
glucose = st.number_input("Glucose", value=90.0)
cholesterol = st.number_input("Cholesterol", value=180.0)
smoking = st.checkbox("Smoker")
alcohol = st.checkbox("Alcohol Use")

if st.button("Analyze"):
    payload = {
        "age": age, "weight": weight, "height": height,
        "systolic": systolic, "diastolic": diastolic,
        "glucose": glucose, "cholesterol": cholesterol,
        "smoking": smoking, "alcohol": alcohol
    }
    r = requests.post(f"{API}/predict", json=payload)
    out = r.json()
    st.subheader(f"Risk: {out['risk_score']:.1f}% — {out['risk_label']}")
    st.write(out["recommendation"])
