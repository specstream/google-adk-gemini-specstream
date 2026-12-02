"""An Agent Development Kit agent with live web search and page reading from SpecStream.

    adk run adk_agent      # in the terminal
    adk web                # in the ADK dev UI, then pick adk_agent

GEMINI_MODEL picks the model (default gemini-flash-latest).
"""

import os
import sys
from pathlib import Path

from google.adk.agents import Agent

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools import read_pages, web_search  # noqa: E402

root_agent = Agent(
    name="live_web_researcher",
    model=os.environ.get("GEMINI_MODEL", "gemini-flash-latest"),
    description="Answers from the live web and cites its pages.",
    instruction=(
        "Answer from the live web. Call web_search first, call read_pages on the two or three results that answer "
        "best, quote only what those pages say, and end with the URLs you used."
    ),
    tools=[web_search, read_pages],
)
