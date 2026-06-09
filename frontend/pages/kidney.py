import streamlit as st
import numpy as np
import pandas as pd
import os
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
)

from backend.kidney_predictor import predict_kidney
from backend.recommendation_engine import kidney_recommendations
from backend.diet_plans import kidney_diet
from backend.exercise_plans import kidney_exercises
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

st.title("🩺 Kidney Disease Prediction")

age = st.number_input("Age")
bp = st.number_input("Blood Pressure")
sg = st.number_input("Specific Gravity")
al = st.number_input("Albumin")
su = st.number_input("Sugar")
bgr = st.number_input("Blood Glucose Random")
bu = st.number_input("Blood Urea")
sc = st.number_input("Serum Creatinine")
hemo = st.number_input("Hemoglobin")
pcv = st.number_input("Packed Cell Volume")
wc = st.number_input("White Blood Cell Count")

if st.button("🔍 Predict Kidney Disease"):

    data = np.array([[
        age, bp, sg, al, su,
        bgr, bu, sc, hemo,
        pcv, wc
    ]])

    prediction, score = predict_kidney(data)

    st.metric(
        "Kidney Disease Risk Score",
        f"{score}%"
    )

    if prediction == 1:

        st.error("⚠️ High Risk of Kidney Disease")

        st.subheader("💡 Recommendations")

        for item in kidney_recommendations():
            st.success(item)

        st.subheader("🥗 Diet Plan")

        for food in kidney_diet():
            st.write("✅", food)

        st.subheader("🏃 Exercise Plan")

        for exercise in kidney_exercises():
            st.write("🔥", exercise)

        if score > 90:
            st.error(
                "🚨 Immediate medical consultation recommended."
            )

    else:
        st.success("✅ No Kidney Disease Detected")

    # Save History

    os.makedirs("data", exist_ok=True)

    history = pd.DataFrame([{
        "Disease": "Kidney Disease",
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

    generate_report(
        "Kidney Disease",
        score,
        "High Risk" if prediction == 1 else "Low Risk"
    )

    if os.path.exists("health_report.pdf"):

        with open(
            "health_report.pdf",
            "rb"
        ) as file:

            st.download_button(
                "⬇ Download Report",
                data=file,
                file_name="kidney_report.pdf",
                mime="application/pdf"
            )