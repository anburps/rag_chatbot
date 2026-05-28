import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
print("Google API Key:", GOOGLE_API_KEY)

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is not set")


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

FAISS_PATH = os.path.join(BASE_DIR, "app/data/faiss_index")

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200




