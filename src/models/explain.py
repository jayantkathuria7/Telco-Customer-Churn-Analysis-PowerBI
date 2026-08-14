import shap
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from src.data.preprocessing import clean_data
from src.data.features import engineer_features

def create_explainer(model):
    """
    Create and return a SHAP explainer.
    """
    return shap.TreeExplainer(model.named_steps["classifier"])


def prepare_input(customer_data):
    """
    Apply the same preprocessing used during prediction.
    """
    processed = clean_data(customer_data.copy())
    processed = engineer_features(processed)

    return processed

def get_feature_names(model):
    preprocessor = model.named_steps["preprocessor"]

    feature_names = preprocessor.get_feature_names_out()

    feature_names = [
        feature.replace("categorical__", "")
            .replace("numerical__", "")
        for feature in feature_names
    ]

    return np.array(feature_names)

def explain_predictions(model, customer_data):
    """
    Return SHAP values for a customer.
    """

    processed = prepare_input(customer_data)
    preprocessor = model.named_steps["preprocessor"]
    transformed = preprocessor.transform(processed)

    classifier = model.named_steps["classifier"]
    explainer = shap.TreeExplainer(classifier)
    shap_values = explainer(transformed)

    if isinstance(shap_values, list):
        shap_values = shap_values[1]

    elif len(shap_values.shape) == 3:
        shap_values = shap_values[:, :, 1]

    return shap_values

def format_contributors(shap_table, top_n=3):
    return [
        f'{row.Feature} ({row["SHAP Value"]:+.3f})'
        for _, row in shap_table.head(top_n).iterrows()
    ]

def get_top_contributors(model, customer_data, top_n=3):
    shap_values = explain_predictions(model, customer_data)
    
    feature_names = get_feature_names(model)
    top_contributors = []
    for explanation in shap_values:
        values = explanation.values
        importance_order = np.argsort(np.abs(values))[::-1][:10]
        shap_table = pd.DataFrame({
            "Feature": feature_names[importance_order],
            "SHAP Value": values[importance_order],
        })

        top_contributors.append(format_contributors(shap_table, top_n))

    return top_contributors