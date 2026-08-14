import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from config.defaults import CHURN_THRESHOLD
from src.pipelines.predict import load_model, predict_churn
from src.models.explain import get_top_contributors

@st.cache_resource
def get_model():
    return load_model()

def highlight_risk_level(val):
    colors = {
        "Very Safe": "color: green;",
        "Safe": "color: darkgreen;",
        "Likely to Churn": "color: orange;",
        "Very Likely to Churn": "color: red; font-weight: bold;"
    }
    return colors.get(val, "")

def create_prediction_report(model, df):
    results = predict_churn(model, df)
    results["Top Contributors"] = get_top_contributors(model, df)
    return results

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📉",
    layout="wide"
)
st.title("📉 Customer Churn Predictor")
st.write("""
Predict which telecom customers are likely to churn using a trained machine learning model.
Adjust the threshold to control prediction sensitivity.
""")
st.sidebar.header("Model Information")

st.sidebar.write("""
- Algorithm: Random Forest
- Target: Customer Churn
- Threshold: 0.35
- Output: Churn Probability + Risk Level
""")
uploaded_file = st.file_uploader("Upload customer dataset (.csv)", type=["csv"])
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    with st.expander("Dataset Preview"):
        st.dataframe(df)
    model = get_model()
    if st.button("Predict"):
        try:
            with st.spinner("Predicting churn..."):
                results = create_prediction_report(model, df)
        except Exception as e:
            st.error(f"Prediction failed: {e}")
            st.stop()
                            
        styled_df = results.style.map(highlight_risk_level, subset=["Risk Level"])
        st.dataframe(styled_df, width="stretch", hide_index=True)
        csv = results.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download Predictions",
            csv,
            "predictions.csv",
            "text/csv"
        )
        st.subheader("Prediction Summary")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "Customers at Risk",
                (results["Prediction"] == "Yes").sum()
            )
        with col2:
            st.metric(
                "Customers Safe",
                (results["Prediction"] == "No").sum()
            )
        with col3:
            st.metric(
                "Average Churn Probability",
                f"{results['Churn Probability'].mean():.1%}"
            )