import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Text chunking config
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

# Vector DB collection names
DISEASE_COLLECTION = "citrus_diseases"
SCHEME_COLLECTION = "gov_schemes"
