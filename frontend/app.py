import streamlit as st
import os

st.set_page_config(
    page_title="HealSync AI",
    page_icon="🩺",
    layout="wide"
)

css_path = os.path.join(
    os.path.dirname(__file__),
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
<div style="
background:linear-gradient(135deg,#2563eb,#0891b2,#0f766e);
padding:50px;
border-radius:25px;
text-align:center;
margin-bottom:30px;
">

<h1 style="
color:white;
font-size:65px;
font-weight:900;
">
🩺 HealSync AI
</h1>

<h3 style="color:white;">
AI-Powered Healthcare Intelligence Platform
</h3>

<p style="color:white;font-size:18px;">
Disease Prediction • AI Recommendations • Healthcare Analytics
</p>

</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.3, 1])

with left:
    st.markdown("""
    ## Revolutionizing Healthcare with AI

    HealSync AI combines Machine Learning,
    Predictive Analytics and Healthcare Intelligence
    for disease prediction and health monitoring.

    ### Key Benefits

    ✅ Early Disease Detection

    ✅ Personalized Health Insights

    ✅ AI Healthcare Assistant

    ✅ Medical Report Generation

    ✅ Healthcare Analytics Dashboard
    """)

    st.success(
        "🎯 Supporting SDG 3: Good Health & Well-being"
    )

with right:
    st.image(
        "https://images.unsplash.com/photo-1576091160550-2173dba999ef?w=1000",
        use_container_width=True
    )

st.divider()

st.subheader("📈 Platform Statistics")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Predictions", "50K+")

with c2:
    st.metric("Accuracy", "95%")

with c3:
    st.metric("Disease Models", "3")

with c4:
    st.metric("AI Support", "24/7")

st.divider()

st.subheader("🧬 Disease Detection Modules")

a, b, c = st.columns(3)

with a:
    st.markdown("""
    <div class="glass-card">
        <h2>🩸 Diabetes AI</h2>
        <p>Advanced Diabetes Risk Assessment</p>
        <h1>92%</h1>
        <p>Model Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="glass-card">
        <h2>❤️ Heart AI</h2>
        <p>Cardiovascular Risk Prediction</p>
        <h1>89%</h1>
        <p>Model Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

with c:
    st.markdown("""
    <div class="glass-card">
        <h2>🩺 Kidney AI</h2>
        <p>Kidney Health Intelligence</p>
        <h1>95%</h1>
        <p>Model Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("🚀 Platform Features")

f1, f2 = st.columns(2)

with f1:
    st.success("✅ Multi Disease Prediction")
    st.success("✅ AI Healthcare Assistant")
    st.success("✅ Healthcare Dashboard")
    st.success("✅ Prediction History")

with f2:
    st.success("✅ PDF Reports")
    st.success("✅ Patient Profiles")
    st.success("✅ Risk Assessment")
    st.success("✅ Personalized Recommendations")

st.divider()

st.subheader("⭐ Why Choose HealSync AI")

x, y, z = st.columns(3)

with x:
    st.info("🎯 High Accuracy Machine Learning Models")

with y:
    st.info("⚡ Real Time Disease Analysis")

with z:
    st.info("🔒 Secure Healthcare Platform")

st.divider()

st.markdown("""
<div style="text-align:center;">
<h3>👨‍⚕️ Smart Healthcare • AI Intelligence • Predictive Analytics</h3>
<p>Built with Python, Streamlit & Machine Learning</p>
</div>
""", unsafe_allow_html=True)