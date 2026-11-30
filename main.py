print("AI Multi-Agent Assistant")
print("Day 1 setup successful!")

import os
from dotenv import load_dotenv
from google import genai
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain artificial intelligence in simple words."
)

print(response.text)