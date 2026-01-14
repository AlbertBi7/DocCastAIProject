import os
import logging
from google import genai

logging.basicConfig(level=logging.INFO)

class LLMClient:
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment")

        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"

    def generate(self, prompt: str) -> str:
        logging.info("Sending request to Gemini")

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text.strip()
