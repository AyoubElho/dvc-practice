# dvc-practice

Iris MLOps pipeline managed with DVC. The pipeline downloads the dataset, prepares it, trains and evaluates a model, then saves a production model.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
dvc repro
```

The dataset and model files are tracked by DVC. The default remote is Google Drive; run `dvc push` after configuring access to it.
