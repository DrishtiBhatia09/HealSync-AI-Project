import streamlit as st
import numpy as np
import pandas as pd
import os
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
)

from backend.diabetes_predictor import predict_diabetes
from backend.recommendation_engine import diabetes_recommendations
from backend.diet_plans import diabetes_diet
from backend.exercise_plans import diabetes_exercises
from backend.report_generator import generate_report

# CSS
css_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "styles",
    "style.css"
)

with open(css_path, "r", encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.title("🩸 Diabetes Prediction")

col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("Pregnancies", min_value=0)
    glucose = st.number_input("Glucose", min_value=0)
    blood_pressure = st.number_input("Blood Pressure", min_value=0)
    skin_thickness = st.number_input("Skin Thickness", min_value=0)

with col2:
    insulin = st.number_input("Insulin", min_value=0)
    bmi = st.number_input("BMI", min_value=0.0)
    diabetes_pedigree = st.number_input("Diabetes Pedigree Function", min_value=0.0)
    age = st.number_input("Age", min_value=1)

if st.button("🔍 Predict Diabetes"):

    input_data = np.array([[
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        diabetes_pedigree,
        age
    ]])

    prediction, score = predict_diabetes(input_data)

    st.metric(
        "Diabetes Risk Score",
        f"{score}%"
    )

    if prediction == 1:

        st.error("⚠️ High Risk of Diabetes")

        st.subheader("💡 Recommendations")

        for item in diabetes_recommendations():
            st.success(item)

        st.subheader("🥗 Diet Plan")

        for food in diabetes_diet():
            st.write("✅", food)

        st.subheader("🏃 Exercise Plan")

        for exercise in diabetes_exercises():
            st.write("🔥", exercise)

        if score > 90:
            st.error(
                "🚨 Immediate medical consultation recommended."
            )

    else:

        st.success("✅ No Diabetes Detected")

    # Save History

    os.makedirs("data", exist_ok=True)

    history = pd.DataFrame([{
        "Disease": "Diabetes",
        "RiskScore": score,
        "Result": "High Risk" if prediction == 1 else "Low Risk"
    }])

    file_path = "data/history.csv"

    if os.path.exists(file_path):

        history.to_csv(
            file_path,
            mode="a",
            header=False,
            index=False
        )

    else:

        history.to_csv(
            file_path,
            index=False
        )

    # PDF

    if st.button("📄 Generate PDF Report"):

        generate_report(
            "Diabetes",
            score,
            "High Risk" if prediction == 1 else "Low Risk"
        )

    if os.path.exists("health_report.pdf"):

        with open(
            "health_report.pdf",
            "rb"
        ) as file:

            st.download_button(
                label="⬇ Download Report",
                data=file,
                file_name="health_report.pdf",
                mime="application/pdf"
            )