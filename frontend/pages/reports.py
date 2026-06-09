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
    <p>Medical Report Analysis Center</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<h1 class='animate-title'>
📄 Medical Report Upload
</h1>
""", unsafe_allow_html=True)

st.write("Upload your medical reports for future AI-powered analysis.")

uploaded_file = st.file_uploader(
    "Choose a Medical Report",
    type=["pdf", "jpg", "jpeg", "png"]
)

if uploaded_file:

    st.success("✅ Report Uploaded Successfully")

    file_details = {
        "Filename": uploaded_file.name,
        "File Type": uploaded_file.type,
        "File Size (KB)": round(uploaded_file.size / 1024, 2)
    }

    st.subheader("📋 Report Details")
    st.json(file_details)

    if uploaded_file.type.startswith("image"):
        st.image(
            uploaded_file,
            caption="Uploaded Report",
            use_container_width=True
        )

    st.subheader("🤖 AI Analysis Preview")

    st.info("""
🔍 Upcoming Features

• OCR Report Reading

• AI Disease Detection

• Prescription Analysis

• Health Summary Generation

• Risk Score Prediction

• Personalized Health Recommendations
""")

    st.subheader("🚀 Future AI Capabilities")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "OCR Accuracy",
            "98%"
        )

    with col2:
        st.metric(
            "AI Analysis",
            "Coming Soon"
        )

    with col3:
        st.metric(
            "Report Types",
            "PDF / Images"
        )

else:

    st.warning(
        "📂 Please upload a medical report to begin."
    )