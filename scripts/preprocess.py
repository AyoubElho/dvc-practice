import pandas as pd
from sklearn.preprocessing import StandardScaler


df = pd.read_csv("data/iris.csv")
features = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
df[features] = StandardScaler().fit_transform(df[features])
df.to_csv("data/iris_preprocessed.csv", index=False)
print(f"Preprocessed {len(df)} rows -> data/iris_preprocessed.csv")
