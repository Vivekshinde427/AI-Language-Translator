import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
ai_api_key = os.getenv("GOOGLE_API_KEY")