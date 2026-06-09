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

st.markdown("""
<div class='glass-card'>
    <h2>🏥 HealSync AI</h2>
    <p>Advanced Healthcare Intelligence Platform</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<h1 class='animate-title'>
🤖 AI Health Assistant
</h1>
""", unsafe_allow_html=True)

question = st.text_input(
    "Ask a healthcare question"
)

if st.button("Ask AI"):

    q = question.lower()

    if "diabetes" in q:

        st.success("""
🩸 Diabetes Recommendations

✅ Reduce sugar intake

✅ Exercise daily

✅ Drink enough water

✅ Maintain healthy weight

🥗 Foods:
Oats, Brown Rice, Vegetables
""")

    elif "heart" in q:

        st.success("""
❤️ Heart Health Tips

✅ Reduce cholesterol

✅ Avoid smoking

✅ Walk daily

✅ Control blood pressure

🥗 Foods:
Fish, Fruits, Nuts
""")

    elif "kidney" in q:

        st.success("""
🩺 Kidney Care Tips

✅ Drink water

✅ Reduce salt

✅ Monitor BP

✅ Avoid excess painkillers

🥗 Foods:
Cauliflower, Apples, Cabbage
""")

    elif "bmi" in q:

        st.success("""
⚖️ BMI Advice

BMI < 18.5 = Underweight

BMI 18.5 - 24.9 = Healthy

BMI 25 - 29.9 = Overweight

BMI > 30 = Obese
""")

    else:

        st.info("""
⚠️ Please consult a certified doctor
for professional medical advice.
""")