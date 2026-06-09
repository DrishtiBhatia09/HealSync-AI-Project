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
<div class="profile-card">
    <h1>👤 Patient Profile</h1>
    <p>Manage Personal & Medical Information</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="profile-section">', unsafe_allow_html=True)
st.markdown("## 👤 Personal Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Full Name")
    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

with col2:
    phone = st.text_input("Phone Number")
    email = st.text_input("Email")

    blood_group = st.selectbox(
        "Blood Group",
        ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    )

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="profile-section">', unsafe_allow_html=True)
st.markdown("## 📍 Address Information")

address = st.text_area("Address")

c1, c2 = st.columns(2)

with c1:
    city = st.text_input("City")

with c2:
    state = st.text_input("State")

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="profile-section">', unsafe_allow_html=True)
st.markdown("## ❤️ Medical Information")

medical_history = st.text_area(
    "Medical History"
)

allergies = st.text_area(
    "Allergies"
)

current_medications = st.text_area(
    "Current Medications"
)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="profile-section">', unsafe_allow_html=True)
st.markdown("## 📊 Vital Signs")

v1, v2, v3 = st.columns(3)

with v1:
    height = st.number_input(
        "Height (cm)",
        min_value=50
    )

with v2:
    weight = st.number_input(
        "Weight (kg)",
        min_value=1
    )

with v3:
    blood_pressure = st.text_input(
        "Blood Pressure"
    )

heart_rate = st.number_input(
    "Heart Rate (BPM)",
    min_value=30,
    max_value=200
)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="profile-section">', unsafe_allow_html=True)
st.markdown("## 🏃 Lifestyle Information")

l1, l2 = st.columns(2)

with l1:
    smoking = st.selectbox(
        "Smoking",
        ["No", "Yes"]
    )

    alcohol = st.selectbox(
        "Alcohol Consumption",
        [
            "No",
            "Occasionally",
            "Regularly"
        ]
    )

with l2:
    exercise = st.selectbox(
        "Exercise Frequency",
        [
            "Rarely",
            "1-2 Days/Week",
            "3-5 Days/Week",
            "Daily"
        ]
    )

    sleep = st.slider(
        "Sleep Hours",
        1,
        12,
        8
    )

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="profile-section">', unsafe_allow_html=True)
st.markdown("## 🚨 Emergency Contact")

e1, e2 = st.columns(2)

with e1:
    emergency_name = st.text_input(
        "Emergency Contact Name"
    )

with e2:
    emergency_phone = st.text_input(
        "Emergency Contact Number"
    )

st.markdown('</div>', unsafe_allow_html=True)

if st.button("💾 Save Patient Profile"):

    bmi = round(
        weight / ((height / 100) ** 2),
        2
    )

    st.success(
        "Profile Saved Successfully"
    )

    st.markdown(f"""
    <div class="bmi-card">
        <h2>BMI Score</h2>
        <h1>{bmi}</h1>
    </div>
    """, unsafe_allow_html=True)

    if bmi < 18.5:
        st.warning("⚠️ Underweight")

    elif bmi < 25:
        st.success("✅ Healthy Weight")

    elif bmi < 30:
        st.warning("⚠️ Overweight")

    else:
        st.error("🚨 Obese")