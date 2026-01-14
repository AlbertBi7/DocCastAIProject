import sys
from pathlib import Path

# Ensure project root is on sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from services.llm_client import LLMClient

def generate_podcast_script(summary: str) -> str:
    llm = LLMClient()

    prompt = f"""You are a podcast host creating an engaging 1-2 minute podcast script.

Create a conversational podcast script based on this summary:
{summary}

Requirements:
- Start with a warm, engaging introduction
- Explain the main points in a conversational tone
- Use simple language that's easy to understand
- Include smooth transitions between topics
- End with a memorable conclusion
- The script should be around 150-250 words (approximately 1-2 minutes of speaking)
- Write as if you're speaking directly to the listener

Do not use speaker labels like "Host:" - just write the script as continuous speech."""

    return llm.generate(prompt)
