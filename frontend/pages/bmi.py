import streamlit as st
import os

css_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "styles",
    "style.css"
)

if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

st.title("⚖️ BMI Health Assessment")

col1, col2 = st.columns(2)

with col1:
    weight = st.number_input(
        "Weight (kg)",
        min_value=1.0,
        step=0.5
    )

with col2:
    height = st.number_input(
        "Height (m)",
        min_value=0.5,
        step=0.01
    )

if st.button("🔍 Calculate BMI"):

    bmi = weight / (height ** 2)

    st.metric(
        "BMI Score",
        f"{bmi:.2f}"
    )

    st.progress(
        min(int(bmi * 2), 100)
    )

    if bmi < 18.5:

        st.warning("⚠️ Underweight")

        st.info("""
🥗 Recommendations

• Increase calorie intake

• Eat protein-rich foods

• Strength training exercises

• Consult a nutritionist
""")

    elif bmi < 25:

        st.success("✅ Healthy Weight")

        st.info("""
💚 Recommendations

• Maintain balanced diet

• Exercise regularly

• Stay hydrated

• Sleep 7-8 hours daily
""")

    elif bmi < 30:

        st.warning("⚠️ Overweight")

        st.info("""
🏃 Recommendations

• Reduce sugar intake

• Walk 30 minutes daily

• Increase vegetables

• Monitor calories
""")

    else:

        st.error("🚨 Obese")

        st.info("""
🩺 Recommendations

• Consult a healthcare professional

• Follow a structured diet plan

• Daily physical activity

• Monitor blood pressure and sugar levels
""")

    st.subheader("📊 BMI Categories")

    st.table({
        "Category": [
            "Underweight",
            "Normal",
            "Overweight",
            "Obese"
        ],
        "BMI Range": [
            "<18.5",
            "18.5 - 24.9",
            "25 - 29.9",
            "30+"
        ]
    })