import streamlit as st
import numpy as np
import pandas as pd
import os
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
)

from backend.heart_predictor import predict_heart
from backend.recommendation_engine import heart_recommendations
from backend.diet_plans import heart_diet
from backend.exercise_plans import heart_exercises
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

st.title("❤️ Heart Disease Prediction")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=1)
    sex = st.selectbox("Sex", [0, 1])
    cp = st.number_input("Chest Pain Type")
    trestbps = st.number_input("Resting Blood Pressure")
    chol = st.number_input("Cholesterol")
    fbs = st.number_input("Fasting Blood Sugar")

with col2:
    restecg = st.number_input("Rest ECG")
    thalach = st.number_input("Maximum Heart Rate")
    exang = st.number_input("Exercise Induced Angina")
    oldpeak = st.number_input("Old Peak")
    slope = st.number_input("Slope")
    ca = st.number_input("Major Vessels")
    thal = st.number_input("Thal")

if st.button("🔍 Predict Heart Disease"):

    data = np.array([[
        age, sex, cp, trestbps, chol,
        fbs, restecg, thalach,
        exang, oldpeak, slope,
        ca, thal
    ]])

    prediction, score = predict_heart(data)

    st.metric(
        "Heart Disease Risk Score",
        f"{score}%"
    )

    if prediction == 1:

        st.error("⚠️ High Risk of Heart Disease")

        st.subheader("💡 Recommendations")

        for item in heart_recommendations():
            st.success(item)

        st.subheader("🥗 Diet Plan")

        for food in heart_diet():
            st.write("✅", food)

        st.subheader("🏃 Exercise Plan")

        for exercise in heart_exercises():
            st.write("🔥", exercise)

        if score > 90:
            st.error(
                "🚨 Immediate medical consultation recommended."
            )

    else:
        st.success("✅ Heart Looks Healthy")

    # Save History

    os.makedirs("data", exist_ok=True)

    history = pd.DataFrame([{
        "Disease": "Heart Disease",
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
        "Heart Disease",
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
                file_name="heart_report.pdf",
                mime="application/pdf"
            )