import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# CSS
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

st.title("📊 HealSync AI Analytics Dashboard")

try:

    df = pd.read_csv("data/history.csv")

    total_predictions = len(df)

    diabetes_cases = len(
        df[df["Disease"] == "Diabetes"]
    )

    heart_cases = len(
        df[df["Disease"] == "Heart Disease"]
    )

    kidney_cases = len(
        df[df["Disease"] == "Kidney Disease"]
    )

    avg_risk = round(
        df["RiskScore"].mean(),
        2
    )

    max_risk = round(
        df["RiskScore"].max(),
        2
    )

    st.subheader("🏥 Healthcare Overview")

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.metric(
            "Predictions",
            total_predictions
        )

    with c2:
        st.metric(
            "Diabetes",
            diabetes_cases
        )

    with c3:
        st.metric(
            "Heart",
            heart_cases
        )

    with c4:
        st.metric(
            "Kidney",
            kidney_cases
        )

    with c5:
        st.metric(
            "Avg Risk",
            f"{avg_risk}%"
        )

    st.divider()

    left, right = st.columns(2)

    with left:

        disease_count = (
            df.groupby("Disease")
            .size()
            .reset_index(name="Cases")
        )

        fig = px.pie(
            disease_count,
            names="Disease",
            values="Cases",
            hole=0.5,
            title="Disease Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        fig2 = px.bar(
            disease_count,
            x="Disease",
            y="Cases",
            text_auto=True,
            title="Prediction Analytics"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.divider()

    st.subheader("📈 Risk Intelligence")

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=avg_risk,
            title={"text": "Average Risk Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "darkblue"},
                "steps": [
                    {"range": [0, 30], "color": "lightgreen"},
                    {"range": [30, 70], "color": "orange"},
                    {"range": [70, 100], "color": "red"}
                ]
            }
        )
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

    st.divider()

    st.subheader("📋 Recent Predictions")

    st.dataframe(
        df.tail(10),
        use_container_width=True
    )

    st.success(
        f"Highest Risk Detected: {max_risk}%"
    )

except:

    st.warning(
        "No prediction history available."
    )

    st.info(
        "Make some disease predictions first."
    )