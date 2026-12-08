
from dotenv import load_dotenv
from groq import Groq
import os

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("ERROR: API key not found!")
else:
    try:
        client = Groq(api_key=api_key)

        # Test API connection
        models = client.models.list()

        print("SUCCESS! Groq API connected.")
        print("Available models:", len(models.data))

    except Exception:
        print("Connection failed. Check your API key and internet.")
