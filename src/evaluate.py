import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report


df = pd.read_csv("data/iris_preprocessed.csv")
X, y = df.drop(columns=["target"]), df["target"]
target_names = ["setosa", "versicolor", "virginica"]
model = joblib.load("models/random_forest.pkl")

predictions = model.predict(X)
accuracy = accuracy_score(y, predictions)
feature_importances = [
    {"feature": feature, "importance": float(importance)}
    for feature, importance in zip(X.columns, model.feature_importances_)
]

report = classification_report(
    y,
    predictions,
    target_names=target_names,
    output_dict=True,
)
class_metrics = [
    {
        "class": name,
        "precision": report[name]["precision"],
        "recall": report[name]["recall"],
        "f1": report[name]["f1-score"],
        "support": report[name]["support"],
    }
    for name in target_names
]

metrics_dir = Path("metrics")
metrics_dir.mkdir(parents=True, exist_ok=True)
outputs = {
    "eval_metrics.json": {"accuracy_full_data": accuracy},
    "feature_importances.json": feature_importances,
    "class_metrics.json": class_metrics,
}
for filename, data in outputs.items():
    with (metrics_dir / filename).open("w", encoding="utf-8") as metrics_file:
        json.dump(data, metrics_file, indent=2)
