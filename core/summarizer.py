import sys
from pathlib import Path
import logging


# Ensure project root is on sys.path so `services` can be imported when Streamlit
# executes the app from outside the project directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from services.llm_client import LLMClient
llm = LLMClient()

def summarize_text(text: str) -> str:
    
    logging.info(f"Summarizing document ({len(text)} chars)")

    prompt = f"""
Summarize the following document clearly and concisely.

Requirements:
- Preserve all key concepts and definitions
- Use neutral, academic tone
- Do NOT write in podcast or conversational style
- Do NOT add introductions or conclusions
- Structure the summary using clear sections and bullet points where appropriate
- The output should be suitable as input for a podcast script generator

Include:
- Main topic and purpose
- Key concepts and definitions
- Important details and examples
- Relevant academic or exam context

Document:
{text}
"""

    return llm.generate(prompt)
