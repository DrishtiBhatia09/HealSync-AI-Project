import streamlit as st
import pandas as pd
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
    <p>Prediction Analytics Dashboard</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<h1 class='animate-title'>
📜 Prediction History
</h1>
""", unsafe_allow_html=True)

file_path = "data/history.csv"

if os.path.exists(file_path):

    try:

        df = pd.read_csv(file_path)

        df["RiskScore"] = pd.to_numeric(
            df["RiskScore"],
            errors="coerce"
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Predictions",
                len(df)
            )

        with col2:
            st.metric(
                "Average Risk",
                f"{round(df['RiskScore'].mean(), 1)}%"
            )

        with col3:
            st.metric(
                "Highest Risk",
                f"{df['RiskScore'].max()}%"
            )

        st.markdown("### 📋 Prediction Records")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.markdown("### 📊 Risk Score Analytics")

        chart_df = df.set_index("Disease")

        st.bar_chart(
            chart_df["RiskScore"]
        )

        st.markdown("### 🧬 Disease Distribution")

        disease_count = df["Disease"].value_counts()

        st.bar_chart(
            disease_count
        )

    except Exception as e:

        st.error(
            f"Error reading history file: {e}"
        )

else:

    st.warning(
        "⚠️ No Prediction History Found"
    )

    st.info(
        "Make some disease predictions first."
    )