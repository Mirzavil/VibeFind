# VibeFind

A web application that recommends places in Dubai based on user queries and current weather conditions.

This repository has been cleaned for public release. It no longer contains deployment files for Railway and does not include any secret credentials.

## Quick local setup

These steps get VibeFind running locally. The app expects credentials to be provided via environment variables (see `.env.example`). Do NOT commit a `.env` file with real secrets.

1. Create and activate a virtual environment

```powershell
# Windows (PowerShell)
python -m venv env
env\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and fill in your credentials

```powershell
copy .env.example .env
# Then edit .env and set the values (QDRANT_*, GROQ_API_KEY, OPENWEATHER_API_KEY, SECRET_KEY)
```

4. Apply Django migrations (this will create a fresh local database)

```powershell
python manage.py migrate
```

5. (Optional) If you want to populate Qdrant with your own `places.csv`, place the file in the repo root and run:

```powershell
python qdrant_upload.py
```

This script will read `places.csv`, generate embeddings (using `SentenceTransformer`) and upload them to the Qdrant collection defined by `COLLECTION_NAME` in your `.env`.

6. Start the development server

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Notes & security

- The repository intentionally does not include `db.sqlite3` or `.env`. Add secrets to your local `.env` only.
- Required environment variables (see `.env.example`): `QDRANT_ENDPOINT`, `QDRANT_API_KEY`, `GROQ_API_KEY`, `OPENWEATHER_API_KEY`, `COLLECTION_NAME`, `SECRET_KEY`.
- If you don't plan to use Qdrant or the LLM features, you can leave those values empty, but features that call those services will raise clear errors.

## How to try with your `places.csv`

1. Drop a CSV named `places.csv` in the repo root. The script expects a `keywords` column (see `qdrant_upload.py`).
2. Ensure `QDRANT_ENDPOINT` and `QDRANT_API_KEY` are set in `.env`.
3. Run `python qdrant_upload.py` to create the collection and upload vectors.

## If you previously used Railway

- Railway-specific files and automatic deploy instructions have been removed from this public repository. If you want to deploy to a cloud platform, consult that platform's docs and set environment variables in the deployment settings (do not commit them).

## Dataset (`places.csv`) and how the data is used

- The `places.csv` file is treated as the dataset for this project. To try the recommendation features locally, place your `places.csv` file in the repository root. The upload script `qdrant_upload.py` reads this file, generates embeddings from the `keywords` column, and uploads vectors and payloads to the Qdrant collection.
- The CSV must contain a `keywords` column (string of keywords per place). Other columns (name, category, location, details, image_url, map_link, page_url) are preserved in the payload and returned by the app.

## Getting API keys (Groq, OpenWeather, Qdrant)

Below are short instructions and links to create accounts and obtain the API keys required by this project.

- Groq (LLM used for keyword generation)
	1. Visit https://www.groq.ai/ and create an account.
	2. After logging in, go to the API / Keys section and create an API key.
	3. Copy the key and add it to your local `.env` as `GROQ_API_KEY`.

- OpenWeather (weather data)
	1. Visit https://openweathermap.org/ and sign up for a free account.
	2. In your account dashboard, create an API key (often called "API keys" or "appid").
	3. Copy the key and add it to your local `.env` as `OPENWEATHER_API_KEY`.

- Qdrant (vector storage)
	1. For a managed service, visit https://cloud.qdrant.io/ and sign up; or self-host using https://qdrant.tech/.
	2. Create a project/cluster and obtain the HTTP endpoint (URL) and an API key/token.
	3. Add the endpoint to `.env` as `QDRANT_ENDPOINT` and the token as `QDRANT_API_KEY`.
	4. Choose a `COLLECTION_NAME` (default in this repo: `final_places3`).

Note: After creating each key, keep them local only — do not commit them to git. Use the `.env` file to store them and ensure `.env` is listed in `.gitignore` (already included).

## Where to put credentials

- Copy `.env.example` to `.env` at the repository root:

```powershell
copy .env.example .env
# Edit .env with your keys (use a text editor)
```

- The project reads environment variables from `.env` via `python-dotenv` when running locally. Keep the `.env` file private and never push it to GitHub.

## Uploading `places.csv` to Qdrant (step-by-step)

1. Ensure you have added `QDRANT_ENDPOINT` and `QDRANT_API_KEY` to your local `.env`.
2. Place your `places.csv` in the repository root. The CSV must include a `keywords` column.
3. (Optional) If you haven't installed dependencies yet:

```powershell
pip install -r requirements.txt
```

4. Run the uploader script. This will generate embeddings using `SentenceTransformer` and upload them in batches to Qdrant.

```powershell
python qdrant_upload.py
```

5. After upload, the collection named in `COLLECTION_NAME` will contain vectors and payloads. The web app (when run locally) will query that collection to serve recommendations.

## Notes about model downloads and runtime

- `qdrant_upload.py` uses `SentenceTransformer('all-MiniLM-L6-v2')` which downloads a small model the first time you run it. Ensure you have internet access and some free disk space.
- The Groq LLM is called at runtime by `main/agents.py` if `GROQ_API_KEY` is present. If you do not provide an LLM key, that feature will raise a clear error — you can still test Qdrant-only functionality.

---

If you'd like, I can also add:
- a tiny `scripts/validate_env.py` that checks required env vars and prints friendly messages before running `qdrant_upload.py` or the server
- an example `places.csv` with a couple of rows (synthetic) to help new users try the upload locally

Tell me which of those extras you'd like and I will add them.

---

If you'd like, I can also:
- create a small CONTRIBUTING.md with instructions for contributors
- add a GitHub Actions workflow for tests (if you want CI)
- add a short script that validates `.env` has required keys before running `qdrant_upload.py`
