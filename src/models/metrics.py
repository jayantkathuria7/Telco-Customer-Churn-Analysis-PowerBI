from typing import Literal
import io
import json
import joblib
from sklearn.metrics import confusion_matrix, classification_report, roc_auc_score
from config.paths import PROJECT_ROOT, MODELS_METADATA_FILE
from datetime import datetime

def get_dataset_metadata(data, data_path):
    file_size = data_path.stat().st_size
    return {
        "name": data_path.name,
        "path": str(data_path.relative_to(PROJECT_ROOT)),
        "size": f"{file_size / (1024*1024):.2f} MB",
        "rows": data.shape[0],
        "features": data.shape[1]
        }

def get_evaluation_metrics(y_true, probabilities, predictions, training_time):
    cm = confusion_matrix(y_true, predictions)
    report = classification_report(y_true, predictions, output_dict=True)

    return {
        "training_time": training_time,
        "confusion_matrix": {
            "tp": int(cm[0][0]),
            "fp": int(cm[0][1]),
            "fn": int(cm[1][0]),
            "tn": int(cm[1][1]),
        },
        "accuracy": report["accuracy"],
        "precision": (report["0"]["precision"]+report["1"]["precision"])/2,
        "recall": (report["0"]["recall"]+report["1"]["recall"])/2,
        "f1-score": (report["0"]["f1-score"]+report["1"]["f1-score"])/2,
        "roc_auc_score": roc_auc_score(y_true, probabilities)
    }

def get_model_metadata(model, model_name, version_number, threshold, status=Literal["candidate", "production"]):
    buffer = io.BytesIO()
    joblib.dump(model, buffer)
    model_size_bytes = buffer.tell()

    return {
        "timestamp": datetime.now().isoformat(sep=" "), 
        "model_id": model_name.lower().replace(" ","_") + f"_v{version_number}",
        "model_name": model_name,
        "model_size": f"{model_size_bytes / (1024 * 1024):.2F} MB", 
        "version": version_number,
        "status": status,
        "threshold": threshold
    }

def save_metrics(new_metrics, save_path=MODELS_METADATA_FILE):
    if save_path.exists():
        with open(save_path, "r") as f:
            metrics = json.load(f)
    else:
        metrics = []

    metrics.append(new_metrics)

    with open(save_path, "w") as f:
        json.dump(metrics, f, indent=4)
    print("Metrics saved:",save_path)