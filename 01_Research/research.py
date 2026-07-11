from pathlib import Path
import json
import os

from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def research_topic(topic: str):

    prompt = f"""
Research this YouTube documentary topic.

Topic:
{topic}

Return ONLY valid JSON.

{{
  "title":"",
  "summary":"",
  "facts":[],
  "timeline":[],
  "keywords":[]
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    text = response.text

