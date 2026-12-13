import json
from pathlib import Path

import joblib
import pandas as pd
import yaml
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


with open("params.yaml", encoding="utf-8") as params_file:
    params = yaml.safe_load(params_file)["train"]

df = pd.read_csv("data/iris_preprocessed.csv")
X, y = df.drop(columns=["target"]), df["target"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=params["test_size"],
    random_state=params["random_state"],
)

model = RandomForestClassifier(
    n_estimators=params["n_estimators"],
    max_depth=params["max_depth"],
    random_state=params["random_state"],
)
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test))

Path("models").mkdir(parents=True, exist_ok=True)
joblib.dump(model, "models/random_forest.pkl")

Path("metrics").mkdir(parents=True, exist_ok=True)
with open("metrics/train_metrics.json", "w", encoding="utf-8") as metrics_file:
    json.dump({"accuracy_test": accuracy}, metrics_file, indent=2)
