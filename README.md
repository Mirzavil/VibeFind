# 🌆 VibeFind

**VibeFind** is a Django web application that recommends places in **Dubai** based on user queries and current weather conditions.  
It uses **Qdrant** for vector search, **SentenceTransformer** for embeddings, **Groq** (optional) for keyword generation, and **OpenWeather** for weather data.

---

## Features
- Semantic place recommendations (vector search)
- Weather-aware suggestions using OpenWeather
- Optional LLM-powered keyword enhancement (Groq)
- Simple local setup for experimentation

---

## Tech Stack
- **Backend:** Django, Python  
- **Vector DB:** Qdrant (cloud or self-hosted)  
- **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`)  
- **APIs:** Groq (optional), OpenWeather  
- **Env management:** `python-dotenv`

---

## Quick Local Setup

> Tested on Windows PowerShell. Adjust commands for macOS/Linux (use `python3` and `source env/bin/activate`).

## 1. Clone repo and enter directory
```bash
git clone https://github.com/yourusername/vibefind.git
cd vibefind
```

## 2. Create and activate a virtual environment

### Windows (PowerShell)
```powershell
python -m venv env
env\Scripts\Activate.ps1
```

---

## 3. Install dependencies
```powershell
pip install -r requirements.txt
```

---

## 4. Set up environment variables

Copy `.env.example` to `.env` and fill in your API credentials:
```powershell
copy .env.example .env
# Edit .env with your API keys
```

You’ll need to set:
```
QDRANT_ENDPOINT=
QDRANT_API_KEY=
GROQ_API_KEY=
OPENWEATHER_API_KEY=
SECRET_KEY=
COLLECTION_NAME=final_places3
```

---

# 🗃️ Dataset: places.csv

The app uses `places.csv` as its dataset for recommendations.

### Format requirements
- The CSV must contain a column named `keywords`.
- Other optional columns include:  
  `name`, `category`, `location`, `details`, `image_url`, `map_link`, `page_url`.

### Example workflow
1. Place your `places.csv` in the project root.  
2. Ensure your `.env` is correctly configured with Qdrant credentials.  
3. Run:
   ```powershell
   python qdrant_upload.py
   ```

### This script:
- Reads `places.csv`
- Generates embeddings using `SentenceTransformer`
- Uploads vectors and metadata to Qdrant

---

# ☁️ Required API Keys

### 🔹 Groq (LLM for keyword generation)
1. Visit [Groq](https://console.groq.com/home) and sign up.  
2. Generate an API key from the dashboard.  
3. Add it to `.env` as:
   ```
   GROQ_API_KEY=your_key
   ```

### 🔹 OpenWeather (Weather data)
1. Go to [OpenWeather](https://openweathermap.org/) and create a free account.  
2. Generate an API key under “API Keys”.  
3. Add it to `.env` as:
   ```
   OPENWEATHER_API_KEY=your_key
   ```

### 🔹 Qdrant (Vector storage)
1. Sign up at [Qdrant Cloud](https://cloud.qdrant.io/) or self-host from [Qdrant.tech](https://qdrant.tech/).  
2. Create a project and note the endpoint and API key.  
3. Add to `.env` as:
   ```
   QDRANT_ENDPOINT=https://your-endpoint
   QDRANT_API_KEY=your_api_key
   ```

---

# 🧠 Uploading Data to Qdrant (Step-by-Step)

1. Ensure `.env` is correctly filled with `QDRANT_ENDPOINT` and `QDRANT_API_KEY`.  
2. Place your `places.csv` file in the repository root.  
3. Run:
   ```powershell
   python qdrant_upload.py
   ```
4. The script will:
   - Load the CSV  
   - Generate embeddings via `SentenceTransformer('all-MiniLM-L6-v2')`  
   - Upload data in batches to Qdrant under your chosen `COLLECTION_NAME`

---

# ▶️ Running the App Locally

After data upload, run the web app:
```powershell
python manage.py migrate
python manage.py runserver
```

Then open your browser at  
👉 [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

# 🧩 Notes

- The first run of `qdrant_upload.py` will download the **SentenceTransformer** model. Ensure you have an internet connection.  
- Without a valid `GROQ_API_KEY`, keyword generation will be disabled, but you can still test Qdrant-only features.  
- The app uses environment variables managed by **python-dotenv** for smooth local development.

---

# ✨ Author

**Muhammed Mirza Villantakath**  
📍 University of Birmingham Dubai  
💼 [LinkedIn](https://linkedin.com/in/mirza-villan) | 🧠 AI & Software Enthusiast

