
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file.")

# Create Gemini client
client = genai.Client(api_key=API_KEY)

# Select Gemini model
MODEL_NAME = "gemini-3.5-flash-lite"


def generate_text(prompt):

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
