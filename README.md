# Google ADK and Gemini function calling with live web search and page reading

Give a Gemini agent the live web through [SpecStream](https://specstream.ai/integrations/gemini?src=gh-google-adk), the live web data engine: search at $1 per 1,000 calls on the fast tier (937 ms median over 6,548 live calls in the 7 days to December 1, 2026), and page reading at $0.80 per 1,000 pages. A page with no text is not charged.

| File | What it is |
|---|---|
| `tools.py` | `web_search` and `read_pages` as plain Python functions; ADK and google-genai both build the Gemini function declarations from them |
| `adk_agent/agent.py` | An Agent Development Kit `root_agent` with both tools, for `adk run` and `adk web` |
| `run_adk.py` | The same agent from Python with `InMemoryRunner` |
| `gemini_function_calling.py` | Gemini automatic function calling with the google-genai SDK, no framework |
| `specstream_api.py` | The two calls the tools wrap, `search()` and `extract()`, standard library only |

## Run it

Get a key under Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace). A new account gets $2 of credit with no card: 2,000 fast searches or 2,500 pages read. Gemini needs its own key from Google AI Studio.

```bash
git clone https://github.com/specstream/google-adk-gemini-specstream
cd google-adk-gemini-specstream
python specstream_api.py check          # live, no key, no cost

pip install -r requirements.txt
export SPECSTREAM_API_KEY=your_key GOOGLE_API_KEY=your_gemini_key GOOGLE_GENAI_USE_VERTEXAI=FALSE

adk run adk_agent "Which US states passed AI hiring laws in 2026?"
adk web                                  # the ADK dev UI, then pick adk_agent
python run_adk.py "Who won the 2026 Turing Award?"
python gemini_function_calling.py "What changed in the latest Kubernetes release?"
```

`GEMINI_MODEL` picks the model; the default is `gemini-flash-latest`.

## The agent

```python
from google.adk.agents import Agent
from tools import read_pages, web_search

root_agent = Agent(
    name="live_web_researcher",
    model="gemini-flash-latest",
    instruction="Search the live web, read the best pages, quote them and end with their URLs.",
    tools=[web_search, read_pages],
)
```

A failed call comes back to Gemini as `{"error": "..."}` instead of stopping the run, so the agent can say what went wrong.

## On the MCP server instead

The same tools run from `https://api.specstream.ai/mcp`, a Streamable HTTP MCP server, with your key as a Bearer token: ADK's `McpToolset` and the Gemini CLI connect to it as they do to any HTTP MCP server. Setup: [specstream.ai/docs/mcp/gemini](https://specstream.ai/docs/mcp/gemini).

## What the tools return

`web_search` returns each result's `title`, `url`, `published` date and a `snippet` of the page lines that best match the question. `read_pages` returns each page's main text as Markdown, without menus, footers or ads, with `title`, `published` and a `status`: `ok`, `blocked`, `not_found`, `empty`, `unsupported` or `invalid_url`. PDFs, Word and Excel files come back as text. When a live page is slow or refuses, the text comes from SpecStream's own dated copy, marked `read_from: archive`.

`python specstream_api.py check` runs live with no key and costs nothing: it reaches the API, counts the 70 drop-in APIs that answer there and searches the ready data lists. With `SPECSTREAM_API_KEY` set it also runs one fast search.

## Prices

| | Price |
|---|---|
| Fast web search | $1 per 1,000 searches |
| Web search, full engine | $5 per 1,000 searches |
| Extract API | $0.80 per 1,000 pages |
| Deep Search | 5¢, 15¢ or $1 a row; duplicates and rows a page contradicts are free |
| Free credit when you sign up | $2, which is 2,000 fast searches, no card |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |

## More

* SpecStream for agent builders: [specstream.ai/for/agent-builders](https://specstream.ai/for/agent-builders)
* MCP server setup for every client: [specstream.ai/docs/mcp](https://specstream.ai/docs/mcp)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)
* More starters: [github.com/specstream](https://github.com/specstream)

## Compare and switch

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* EU compliance data on the same key: [DORA Register of Information template](https://specstream.ai/dora-register-of-information-template), [NIS2 vendor monitoring](https://specstream.ai/nis2-vendor-monitoring), [EU AI Act vendor inventory](https://specstream.ai/eu-ai-act-vendor-inventory) and [due diligence answers](https://specstream.ai/compliance-ddq)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder), and open samples with DOIs: [SpecStream tools](https://zenodo.org/records/23904369) and [Open Web Authority 100K](https://zenodo.org/records/24798026)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
