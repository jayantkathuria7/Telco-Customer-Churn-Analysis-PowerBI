import joblib
import pandas as pd
from config.paths import CURRENT_MODEL_DIR
from src.data.preprocessing import clean_data
from src.data.features import engineer_features

def load_model():
    current_model = next(CURRENT_MODEL_DIR.glob("*.pkl"))
    return joblib.load(current_model)

def check_for_missing_values(df):
    missing_columns = df.columns[df.isna().any()].tolist()

    if missing_columns:
        raise ValueError(
            f"Missing values found in columns: {', '.join(missing_columns)}."
        )
    
def get_risk_level(prob):
    """
    <15%: very low predicted risk
    15-35%: below the decision threshold, so considered safe
    35-60%: above the threshold but only moderately confident
    60-80%: high confidence
    >80%: very high confidence
    """
    if prob < 0.15:
        return "Very Safe"
    elif prob < 0.35:
        return "Safe"
    elif prob < 0.60:
        return "Neutral"
    elif prob < 0.80:
        return "Likely to Churn"
    return "Very Likely to Churn"

def preprocess_for_prediction(customer_data):
    check_for_missing_values(customer_data.copy())    
    processed_data = clean_data(customer_data.copy())
    processed_data = engineer_features(processed_data)
    return processed_data

def predict_churn(model, customer_data, threshold=0.35):
    processed_data = preprocess_for_prediction(customer_data)
    churn_probabilities = model.predict_proba(processed_data)[:, 1]
    
    return pd.DataFrame({
        "customerID": customer_data["customerID"],
        "Prediction": ["Yes" if probability >= threshold else "No" for probability in churn_probabilities],
        "Churn Probability": churn_probabilities,
        "Risk Level": [
            get_risk_level(probability)
            for probability in churn_probabilities
        ],
    })