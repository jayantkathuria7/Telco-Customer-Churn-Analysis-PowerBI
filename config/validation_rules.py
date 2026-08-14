
CATEGORICAL_RULES = {
    "gender": {"Male", "Female"},
    "senior_citizen": {"Yes", "No"},
    "partner": {"Yes", "No"},
    "dependents": {"Yes", "No"},
    "phone_service": {"Yes", "No"},
    "multiple_lines": {"No phone service", "No", "Yes"},
    "internet_service": {"DSL", "Fiber optic", "No"},
    "online_security": {"No", "Yes", "No internet service"},
    "online_backup": {"No", "Yes", "No internet service"},
    "device_protection": {"No", "Yes", "No internet service"},
    "tech_support": {"No", "Yes", "No internet service"},
    "streaming_tv": {"No", "Yes", "No internet service"},
    "streaming_movies": {"No", "Yes", "No internet service"},
    "contract": {"Month-to-month", "One year", "Two year"},
    "paperless_billing": {"Yes", "No"},
    "payment_method": {
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    }
}
NUMERICAL_RULES = {
    "tenure": (0, None),
    "monthly_charges": (0, None),
    "total_charges": (0, None),
    "num_admin_tickets": (0, None),
    "num_tech_tickets": (0, None)
}

BUSINESS_RULES = {
        "phone_service_consistency": lambda df:
            (df["phone_service"] == "No") &
            (df["multiple_lines"] != "No phone service"),

        "internet_services_consistency": lambda df:
            (df["internet_service"] == "No") &
            (
                (df["online_security"] != "No internet service") |
                (df["online_backup"] != "No internet service") |
                (df["device_protection"] != "No internet service") |
                (df["tech_support"] != "No internet service") |
                (df["streaming_tv"] != "No internet service") |
                (df["streaming_movies"] != "No internet service")
            )
}
REQUIRED_COLUMNS = {'customerID', 'gender', 'SeniorCitizen', 'Partner', 'Dependents',
       'tenure', 'PhoneService', 'MultipleLines', 'InternetService',
       'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport',
       'StreamingTV', 'StreamingMovies', 'Contract', 'PaperlessBilling',
       'PaymentMethod', 'MonthlyCharges', 'TotalCharges', 'numAdminTickets',
       'numTechTickets'}