import joblib
import shutil
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
from config.paths import CURRENT_MODEL_DIR, ARCHIVED_MODELS_DIR

def create_pipeline(preprocessor, model=None):
    if model is None:
        model = RandomForestClassifier()
    return Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", model)
    ])

def build_cross_validation(estimator, parameter_grid, scoring="f1"):
    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    return  RandomizedSearchCV(
        estimator=estimator,
        param_distributions=parameter_grid,
        n_iter=20,
        scoring=scoring,
        cv=cv,
        random_state=42,
        n_jobs=4
    )

def archive_models():
    current_model = next(CURRENT_MODEL_DIR.glob("*.pkl"))
    if current_model:
        shutil.move(current_model, ARCHIVED_MODELS_DIR / current_model.name)

def save_model(model, model_name, version):
    archive_models()
    model_id = model_name.lower().replace(" ","_") + f"_v{version}"
    joblib.dump(model, CURRENT_MODEL_DIR / f"{model_id}.pkl")
    print("Model trained and saved:",CURRENT_MODEL_DIR / f"{model_id}.pkl")