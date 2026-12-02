"""SpecStream as two plain Python functions. ADK and the google-genai SDK both read the signature and docstring and
turn each function into a Gemini function declaration, so the same two functions serve both."""

from specstream_api import SpecStreamError, extract, search


def web_search(query: str, num: int = 10) -> dict:
    """Search the live web: up to `num` results, each with title, url, publish date and the best matching lines.

    Args:
        query: the question in everyday words, in any language.
        num: how many results, 1 to 10.
    """
    try:
        return search(query, num=max(1, min(num, 10)))
    except SpecStreamError as error:
        return {"error": str(error)}


def read_pages(urls: list[str]) -> dict:
    """Read the main text of 1 to 20 web pages or documents (PDF, Word, Excel) as Markdown, with title and date.

    Args:
        urls: the full addresses of the pages to read.
    """
    try:
        return {"pages": extract(urls)}
    except SpecStreamError as error:
        return {"error": str(error)}
