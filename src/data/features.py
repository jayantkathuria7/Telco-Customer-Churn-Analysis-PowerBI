import pandas as pd

def create_tenure_group(df):
    df["tenure_group"] = pd.cut(df["tenure"], bins=[0,20,40,60,80], labels=["0-20M","20-40M","40-60M","60-80M"])
    return df

def engineer_features(df):
    df = create_tenure_group(df)
    return df