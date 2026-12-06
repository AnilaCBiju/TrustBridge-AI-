
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)

print("Testing Gemini connection...")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Introduce yourself as SmartSupport AI in one sentence."
)

print("\nGemini Response:")
print(response.text)

print("\nGemini connection successful!")
