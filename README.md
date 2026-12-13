# dvc-practice

Iris MLOps pipeline managed with DVC. The pipeline downloads the dataset, prepares it, trains and evaluates a model, then saves a production model.

## Run locally

Use Python 3.12 so the scikit-learn version matches the saved production model.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
dvc repro
```

The dataset and model files are tracked by DVC. Pull requests reproduce the pipeline from the source code and do not need Google Drive credentials. Pushes to `main` pull and push DVC outputs using Google Drive OAuth user credentials.

## Configure Google Drive for GitHub Actions

The remote folder is in a personal Google **My Drive**. Google service accounts cannot own files there, so this project uses OAuth credentials for the Drive owner. An OAuth client download with a top-level `"installed"` field is **not** the user credentials that DVC needs in CI.

1. Configure the OAuth desktop client's `client_id` and `client_secret` locally with `dvc remote modify --local gdriveremote gdrive_client_id ...` and `dvc remote modify --local gdriveremote gdrive_client_secret ...`. Do not commit `.dvc/config.local`.
2. Set a local credentials file with `dvc remote modify --local gdriveremote gdrive_user_credentials_file .dvc/tmp/gdrive-user-credentials.json`, then run `dvc pull`. Sign in to the Google account that owns the remote folder and grant Drive access. DVC saves OAuth user credentials with a refresh token in that ignored file.
3. In the repository's **Settings → Secrets and variables → Actions**, replace `GDRIVE_CREDENTIALS_DATA` with the **entire contents** of `.dvc/tmp/gdrive-user-credentials.json`. Its top-level `_class` should be `OAuth2Credentials`, and `refresh_token` must be nonempty. Keep this file and secret private.
4. Rerun the `main` workflow. Its validation step checks the credential format before `dvc pull`.

If the custom Google OAuth app is **External / Testing**, Google expires its refresh tokens after seven days. Publish the OAuth app or use a production OAuth client before relying on this secret for long-running CI; then authorize again and replace the secret with the new DVC user credentials.

## Docker image

The GitHub Actions image job pulls `models/production_model.pkl` before building the image. For a local build, run `dvc pull models/production_model.pkl` first, then `docker build -t iris-production .`. The container's default command runs `dvc pull && dvc repro`, so pass `GDRIVE_CREDENTIALS_DATA` to `docker run` at runtime. The credential is excluded from the image build context.
