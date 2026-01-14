from google import genai
import os

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL = "models/gemini-2.5-flash"

response = client.models.generate_content(
    model=MODEL,
    contents="Summarize Artificial Intelligence in one sentence."
)

print(response.text)