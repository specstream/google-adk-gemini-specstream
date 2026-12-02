"""Run the ADK agent from Python with an in-memory runner.

    python run_adk.py "Which US states passed AI hiring laws in 2026?"
"""

import asyncio
import sys

from google.adk.runners import InMemoryRunner

from adk_agent.agent import root_agent


async def main(question: str) -> None:
    runner = InMemoryRunner(agent=root_agent, app_name="specstream_live_web")
    await runner.run_debug(question)


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "Which US states passed AI hiring laws in 2026?"))
