# dvc-practice

Iris MLOps pipeline managed with DVC. The pipeline downloads the dataset, prepares it, trains and evaluates a model, then saves a production model.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
dvc repro
```

The dataset and model files are tracked by DVC. Pull requests reproduce the pipeline from the source code and do not need Google Drive credentials. Pushes to `main` pull and push DVC outputs using a Google Drive service account.

## Configure Google Drive for GitHub Actions

The DVC remote in `.dvc/config` has `gdrive_use_service_account = true`. Create a **service account JSON key** in a Google Cloud project with the Google Drive API enabled. Share the remote folder in Google Drive with the key's `client_email` as an editor. In the repository's **Settings → Secrets and variables → Actions**, set the repository secret `GDRIVE_CREDENTIALS_DATA` to the **entire contents** of that JSON key. The JSON must have `"type": "service_account"` at its top level.

An OAuth client download with a top-level `"installed"` or `"web"` field is a different credential type and causes `Unexpected credentials type ... Expected service_account` during `dvc pull`. Keep the JSON key out of Git. For local use, set the ignored `.dvc/config.local` option `gdrive_service_account_json_file_path` to the key's actual path, or set `GDRIVE_CREDENTIALS_DATA` to its JSON contents.

After updating the secret, rerun the failed GitHub Actions workflow. The validation step checks its format before `dvc pull`.
