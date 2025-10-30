import torch
import requests
import os
import ast
import re
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API endpoints and keys
# Environment configuration
QDRANT_ENDPOINT = os.environ.get('QDRANT_ENDPOINT')
QDRANT_API_KEY = os.environ.get('QDRANT_API_KEY')
COLLECTION_NAME = os.environ.get('COLLECTION_NAME', 'places')
OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY')
GROQ_API_KEY = os.environ.get('GROQ_API_KEY')

# Lazy clients: avoid creating external clients at import time so the app
# can be imported without credentials (helpful for local tests, migrations, etc.)
client = None
groq_client = None

def get_qdrant_client():
    global client
    if client is None:
        if not QDRANT_ENDPOINT or not QDRANT_API_KEY:
            raise RuntimeError('QDRANT_ENDPOINT and QDRANT_API_KEY must be set in the environment to use Qdrant features')
        client = QdrantClient(url=QDRANT_ENDPOINT, api_key=QDRANT_API_KEY)
    return client

def get_groq_client():
    global groq_client
    if groq_client is None:
        if not GROQ_API_KEY:
            raise RuntimeError('GROQ_API_KEY must be set in the environment to call the LLM')
        groq_client = Groq(api_key=GROQ_API_KEY)
    return groq_client

# Load embedding model for similarity search
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

# Load the keywords from KEYWORDS.txt
with open("KEYWORDS.txt", "r") as f:
    KEYWORDS = ast.literal_eval(f.read())

# Fetches current weather information for Dubai using OpenWeatherMap API
def get_current_weather(city="Dubai"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        temperature = data["main"]["temp"]
        weather_description = data["weather"][0]["description"]
        return temperature, weather_description
    else:
        return None, None

# Agent that recommends places based on user queries and current weather
class PlaceRecommendationAgent:
    def __init__(self):
        pass

    def process_query(self, query):
        # Processes the user's query and returns recommended places
        # Step 1: Get current weather conditions
        temperature, weather_desc = get_current_weather()
        
        if temperature is None:
            weather_info = "Weather data unavailable"
        else:
            weather_info = f"{temperature}°C, {weather_desc}"
        
        # Step 2: Generate relevant search keywords based on query and weather
        keywords = self.generate_response(query, weather_info)
        
        # Step 3: Search for matching places using keywords
        recommendations = self.search_places(keywords)
        
        return recommendations

    def generate_response(self, query, weather_info):
        # Generates relevant keywords using AI based on user query and weather information
        prompt = (
            f"""Based on the user query: '{query}' and current weather in Dubai: {weather_info}, 
            please generate 2 relevant keywords and 2 keywords from {KEYWORDS} that would be useful for finding the best places in Dubai.
            Dont repeat keywords.
            
            Format your response as:
            KEYWORDS: keyword1, keyword2, keyword3, keyword4
            
            ONLY include the keywords line and nothing else. The keywords should be simple, specific terms 
            very very related to venue types for the query in Dubai.
            """
        )
        # Call the AI model to get keyword suggestions
        groq = get_groq_client()
        chat_completion = groq.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.3-70b-versatile",
            stream=False,
        )

        response = chat_completion.choices[0].message.content
        print(f"LLM Response: {response}")

        # Extract keywords from the response
        keywords = []
        if "KEYWORDS:" in response:
            keywords_text = response.split("KEYWORDS:")[1].strip()
            keywords = [keyword.strip() for keyword in keywords_text.split(",")][:4]  # Get 4 keywords

        # Ensure we have exactly 4 keywords (duplicate the last one as needed)
        while len(keywords) < 4:
            keywords.append(keywords[-1] if keywords else "dubai")

        print(f"Extracted keywords: {keywords}")
        return keywords

    def search_places(self, keywords):
        # Searches for places in the Qdrant database using the generated keywords
        # Combine the keywords into a single search query
        search_query = " ".join(keywords)
        print(f"Searching with keywords: {search_query}")
        
        # Create embedding vector from the keywords for similarity search
        query_vector = embed_model.encode(search_query).tolist()
        
        # Search in Qdrant vector database
        qdrant = get_qdrant_client()
        search_results = qdrant.search(
            collection_name=COLLECTION_NAME,
            query_vector=query_vector,
            limit=3  # Get the top 3 matches
        )
        
        # Format the results for easier consumption
        results = []
        for point in search_results:
            payload = point.payload
            results.append({
                "name": payload.get("name", "Unknown Place"),
                "category": payload.get("category", "Unknown"),
                "location": payload.get("location_name", "Unknown location"),
                "description": payload.get("details", "No description available"),
                "keywords": payload.get("keywords", ""),
                "map_link": payload.get("map_link", ""),
                "image_url": payload.get("image_url", ""),
                "page_url": payload.get("page_url", ""),
                "suggestion": f"Based on keywords: {', '.join(keywords)}"
            })
        
        print(f"Found {len(results)} results matching keywords: {keywords}")
        return results
