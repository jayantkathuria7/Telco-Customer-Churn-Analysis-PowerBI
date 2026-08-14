import time
from config.paths import RAW_DATA_DIR
from config.param_grid import RANDOM_FOREST_GRID
from config.defaults import CHURN_THRESHOLD
from src.data.preprocessing import load_data, create_preprocessor, preprocess_data
from src.models.utils import create_pipeline
from sklearn.model_selection import train_test_split
from src.models.metrics import get_dataset_metadata, get_model_metadata, get_evaluation_metrics, save_metrics
from src.models.utils import build_cross_validation
from src.models.utils import save_model

def main():
    df = load_data(RAW_DATA_DIR / "telco_customers_raw.xlsx")
    df = preprocess_data(df)

    X = df.drop("churn", axis=1)
    y = df["churn"]

    categorical_cols = X.select_dtypes(include=["object","category"]).columns.to_list()
    numerical_cols = X.select_dtypes(exclude=["object", "category"]).columns.to_list()

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    preprocessor = create_preprocessor(categorical_cols, numerical_cols)
    pipeline = create_pipeline(preprocessor)
    grid_search = build_cross_validation(pipeline, RANDOM_FOREST_GRID, scoring="f1")

    start_time = time.perf_counter()
    grid_search.fit(X_train, y_train)
    training_time = time.perf_counter()-start_time

    model = grid_search.best_estimator_
    save_model(model, model_name="Random Forest", version=1.1)

    y_prob = model.predict_proba(X_test)[:,1]
    y_pred = (y_prob >= CHURN_THRESHOLD).astype(int)  
    metrics = get_model_metadata(model, model_name="Random Forest", version_number=1.1, status="production", threshold=CHURN_THRESHOLD)
    metrics["dataset"] = get_dataset_metadata(df, data_path=RAW_DATA_DIR / "telco_customers_raw.xlsx")
    metrics["evaluation_metrics"] = get_evaluation_metrics(y_test, y_prob, y_pred, training_time)  
    save_metrics(metrics)

    return model

if __name__ == "__main__":
    main()