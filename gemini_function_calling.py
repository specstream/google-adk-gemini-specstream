"""Gemini function calling with the google-genai SDK: pass the two functions as tools and the SDK calls them for
Gemini (automatic function calling) until it answers.

    python gemini_function_calling.py "What changed in the latest Kubernetes release?"
"""

import os
import sys

from google import genai
from google.genai import types

from tools import read_pages, web_search

CONFIG = types.GenerateContentConfig(
    tools=[web_search, read_pages],
    system_instruction="Answer from the live web, quote only what the pages you read say, and end with their URLs.",
)


def ask(question: str) -> str:
    client = genai.Client()
    reply = client.models.generate_content(
        model=os.environ.get("GEMINI_MODEL", "gemini-flash-latest"), contents=question, config=CONFIG
    )
    return reply.text or ""


if __name__ == "__main__":
    print(ask(" ".join(sys.argv[1:]) or "What changed in the latest Kubernetes release?"))
