import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENALEX_API_KEY")

url = "https://api.openalex.org/works"

params = {
    "search": "machine learning",
    "filter": "publication_year:2024,has_abstract:true",
    "per_page": 5,
    "api_key": api_key
}

response = requests.get(url, params=params, timeout=30)

print("STATUS:", response.status_code)
print("RESPONSE:", response.text[:1000])