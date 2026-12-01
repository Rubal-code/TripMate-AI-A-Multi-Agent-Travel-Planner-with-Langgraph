# ✈️ TripMate AI — Multi-Agent Travel Planner with LangGraph

> Turn a single sentence into a full trip plan. A Supervisor agent routes your request to specialist agents — flights, hotels, weather, budget, and itinerary — with a human-in-the-loop approval step before the final plan is generated.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688)](https://fastapi.tiangolo.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Latest-121212)](https://github.com/langchain-ai/langgraph)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13%2B-336791)](https://www.postgresql.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## How it works
The Supervisor only calls the agents a request actually needs — a flight-only question skips the hotel agent. A guardrail check runs before drafting, and the graph pauses (LangGraph `interrupt()`) for your approval before finalizing.

---

## Features

- 🧭 **Supervisor-routed agents** — dynamic selection, not a fixed pipeline
- 🛡️ **Guardrails** — flags out-of-scope requests before execution
- 👤 **Human-in-the-loop** — approve or revise the draft before the final plan
- 🛫 **Live flight data** via AviationStack
- 🏨 **Hotel discovery** via Tavily search
- 🌦️ **Weather via MCP** — custom server (`custom_weather_mcp_server.py`) + client
- 💾 **Persistent threads** — PostgreSQL-backed LangGraph checkpointing
- 🎨 **Clean single-page UI** — vanilla HTML/CSS/JS, no framework, PDF export built in

---

## Quick Start

**Prerequisites:** Python 3.10+, PostgreSQL 13+, and free API keys from [Google AI Studio (Gemini)](https://aistudio.google.com/), [Tavily](https://tavily.com/), and [AviationStack](https://aviationstack.com/).

````bash
git clone https://github.com/Rubal-code/TripMate-AI-A-Multi-Agent-Travel-Planner-with-Langgraph.git
cd TripMate-AI-A-Multi-Agent-Travel-Planner-with-Langgraph

python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
````

Create a `.env` file:

````env
DATABASE_URL=postgresql://user:password@localhost:5432/travel_db
GEMINI_API_KEY=your_gemini_api_key_here
AVIATIONSTACK_API_KEY=your_aviationstack_key_here
TAVILY_API_KEY=your_tavily_key_here
DEFAULT_ORIGIN_IATA=DAC
````

````bash
createdb travel_db
python app.py
````

Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)**.

---

## API

**`POST /api/travel`** — submit a request

````json
{ "message": "Plan a 5 days Dubai trip from Dhaka with flights, hotels and sightseeing.", "thread_id": null }
````

Returns `answer` (or `itinerary` + `requires_approval: true` when a draft needs review), plus `supervisor_reasoning`, `selected_agents`, `guardrail_allowed`, and `thread_id`.

**`POST /api/travel/approve`** — resume after review

````json
{ "thread_id": "thread_abc123", "approved": false, "feedback": "Reduce hotel cost and add one free day." }
````

---

## Project Structure

````
├── app.py                          # FastAPI routes
├── backend.py                      # LangGraph: supervisor, agents, guardrails, HITL
├── custom_weather_mcp_server.py    # MCP weather server
├── mcp_client.py                   # MCP client
├── static/
│   ├── style.css
│   └── script.js
├── templates/
│   └── index.html
├── requirements.txt
└── Dockerfile
````

---

## Troubleshooting

| Issue | Fix |
|---|---|
| `psycopg2.OperationalError` | Check PostgreSQL is running and `DATABASE_URL` is correct |
| Gemini API / Authentication error | Verify `GEMINI_API_KEY` at [aistudio.google.com](https://aistudio.google.com/); check `.env` has no stray spaces |
| Stuck waiting for approval | Expected — the graph pauses until `/api/travel/approve` is called with the same `thread_id` |
| Port already in use | `lsof -i :8000 \| awk '{print $2}' \| xargs kill -9` |

---

## License

MIT — see [LICENSE](LICENSE).

---

**Built with LangGraph, FastAPI, and a supervisor who actually delegates.**