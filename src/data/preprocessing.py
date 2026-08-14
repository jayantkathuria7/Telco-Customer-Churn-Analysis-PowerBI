import re
import pandas as pd
from config.validation_rules import REQUIRED_COLUMNS, CATEGORICAL_RULES, NUMERICAL_RULES, BUSINESS_RULES
from src.data.features import engineer_features
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer

def load_data(path):
    return pd.read_excel(path)

def clean_column_names(column, standardize=False):
    if standardize:
        column = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', column)    #--> camelCase or PascalCase to converting to snake_case
    column = column.lower()
    column = column.strip()
    column = re.sub(r'[^a-zA-Z0-9 _]', '',column)
    column = column.replace(' ','_')
    return column

def validate_categorical_features(df):
    errors = []
    for col, allowed_values in CATEGORICAL_RULES.items():
        invalid = ~df[col].isin(allowed_values)

        if invalid.any():
            errors.append(f"{col}: {invalid.sum()} invalid values\n{df.loc[invalid]}")
    if errors:
        raise ValueError("\n".join(errors))

def validate_numerical_features(df):
    errors = []
    for col, (min_val, max_val) in NUMERICAL_RULES.items():
        invalid = df[col] < min_val

        if max_val is not None:
            invalid |= df[col] > max_val

        if invalid.any():
            errors.append(f"{col}: {invalid.sum()} invalid values\n{df.loc[invalid]}")
    if errors:
        raise ValueError("\n".join(errors))

def validate_business_rules(df):
    errors = []
    for rule_name, rule in BUSINESS_RULES.items():
        invalid = rule(df)
        if invalid.any():
            errors.append(f"{rule_name}: {invalid.sum()} violations\n{df.loc[invalid]}")
    if errors:
        raise ValueError("\n".join(errors))
    
def validate_data(df):
    validate_categorical_features(df)
    validate_numerical_features(df)
    validate_business_rules(df)

def clean_data(df):
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    df = df.rename(columns= lambda x: clean_column_names(x,standardize=True))
    df = df.drop('customer_id', axis=1, errors="ignore")
    df['senior_citizen'] = df['senior_citizen'].map({0:"No", 1:"Yes"})
    df['total_charges'] = pd.to_numeric(df['total_charges'], errors='coerce')
    validate_data(df)
    return df
        
def encode_target_feature(df):
    df['churn'] = df['churn'].map({'No': 0, 'Yes': 1})
    return df

def preprocess_data(df):
    df = clean_data(df)
    df = df.dropna(subset=["total_charges"])
    df = df.drop_duplicates()
    df = engineer_features(df)
    df = encode_target_feature(df)
    return df

def create_preprocessor(categorical_cols, numerical_cols):
    return ColumnTransformer([
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ("numerical", StandardScaler(), numerical_cols)
    ])