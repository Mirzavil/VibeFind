import pandas as pd
import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.http.models import PointStruct, Distance, VectorParams
from tqdm import tqdm

# Load environment variables
load_dotenv()

CSV_PATH = "places.csv"                       
COLLECTION_NAME = os.environ.get('COLLECTION_NAME', 'places')             
BATCH_SIZE = 100                             

# Using keywords column for embeddings
KEYWORD_COLUMN = "keywords"

# Qdrant connection details
QDRANT_ENDPOINT = os.environ.get('QDRANT_ENDPOINT')
QDRANT_API_KEY = os.environ.get('QDRANT_API_KEY')


# Load  data
print("Loading data from CSV...")
data = pd.read_csv(CSV_PATH)

# Verify keywords column exists
if KEYWORD_COLUMN not in data.columns:
    raise ValueError(f"Column '{KEYWORD_COLUMN}' not found in CSV. Available columns: {list(data.columns)}")

# Prepare text for embeddings 
print("Preparing keywords for embeddings...")
texts_to_embed = []
for _, row in data.iterrows():
    # Only use keywords for embedding
    keyword_text = str(row[KEYWORD_COLUMN])
    texts_to_embed.append(keyword_text)

# Generate embeddings
print("Generating embeddings with SentenceTransformer...")
embedding_model = SentenceTransformer('all-MiniLM-L6-v2') 
embeddings = embedding_model.encode(texts_to_embed, show_progress_bar=True)

# Connect to Qdrant
print("Connecting to Qdrant...")
qdrant_client = QdrantClient(
    url=QDRANT_ENDPOINT,
    api_key=QDRANT_API_KEY
)

# Create or use existing collection
try:
    qdrant_client.get_collection(collection_name=COLLECTION_NAME)
    print(f"Collection '{COLLECTION_NAME}' already exists.")
except Exception:
    print(f"Creating collection '{COLLECTION_NAME}'...")
    qdrant_client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=embeddings.shape[1],
            distance=Distance.COSINE  
        )
    )

# Prepare data points for Qdrant
print("Preparing data points...")
vector_points = []
for idx, row in data.iterrows():
    payload = row.to_dict()  
    vector_point = PointStruct(
        id=idx,                      
        vector=embeddings[idx].tolist(), 
        payload=payload              
    )
    vector_points.append(vector_point)

# Upload data in batches
print(f"Uploading data in batches of {BATCH_SIZE}...")
for i in tqdm(range(0, len(vector_points), BATCH_SIZE), desc="Uploading batches"):
    batch = vector_points[i:i+BATCH_SIZE]
    qdrant_client.upsert(
        collection_name=COLLECTION_NAME,
        points=batch
    )

print("Success! Data has been uploaded to Qdrant vector database with ONLY keywords embedded.")
