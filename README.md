A **Supervisor Agent** reads the request and decides which specialist agents are actually needed (a flight-only question doesn't need to spin up the hotel agent), runs them, and passes everything through a **guardrail check** before anything reaches the itinerary stage. A **human-in-the-loop (HITL)** checkpoint then shows you the draft itinerary before the final version is generated — approve it as-is, or send back feedback ("reduce the hotel cost and add one free day") and the graph reroutes through revision.

---

## ✨ Key Features

| Feature | Details |
|---|---|
| 🧭 **Supervisor-routed agents** | A supervisor node inspects the request and dynamically selects which of the flight, hotel, weather, budget, and itinerary agents to invoke — not every request runs every agent |
| 🛡️ **Guardrails** | Requests are checked before execution; blocked/out-of-scope requests are flagged in the UI instead of silently failing |
| 👤 **Human-in-the-loop approval** | LangGraph interrupts the graph after the draft is built, waits for your approval or revision feedback, then resumes |
| 🛫 **Real flight data** | Live flight lookups via the AviationStack API |
| 🏨 **Hotel discovery** | Tavily-powered web search surfaces relevant, current hotel options |
| 🌦️ **Weather via MCP** | A custom Model Context Protocol (MCP) server (`custom_weather_mcp_server.py`) exposes weather tools to the agents through `mcp_client.py` |
| 💰 **Budget-aware planning** | A dedicated budget agent keeps flight + hotel + activity costs aligned to what you specified |
| 💾 **Persistent conversation state** | PostgreSQL-backed LangGraph checkpointing — reload a `thread_id` and the workflow remembers where it left off |
| 🎨 **Polished web UI** | Single-page glassmorphism interface (vanilla HTML/CSS/JS, no framework) with live workflow visualization, agent chips, and one-click PDF export |
| 🐳 **Docker-ready** | `Dockerfile` included for containerized deployment |

---

## 🏗️ Architecture

````

┌─────────────────────────────────────────────────────────────┐
│                     User Request (chat)                       │
└───────────────────────────┬─────────────────────────────────┘
│
▼
┌─────────────────┐
│  Supervisor Agent │  ← decides which agents this request needs
└─────────┬─────────┘
│
┌───────────────┼───────────────┬───────────────┬───────────────┐
▼               ▼               ▼               ▼               ▼
┌──────────┐   ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌────────────┐
│ ✈️ Flight │   │ 🏨 Hotel  │    │ 🌦️ Weather│    │ 💰 Budget │    │ 🗓️ Itinerary│
│  Agent   │   │  Agent   │    │  Agent   │    │  Agent   │    │   Agent    │
│(Aviation │   │ (Tavily) │    │  (MCP)   │    │          │    │            │
│  Stack)  │   │          │    │          │    │          │    │            │
└──────────┘   └──────────┘    └──────────┘    └──────────┘    └─────┬──────┘
│
▼
┌───────────────────┐
│  Guardrail Check    │
└─────────┬───────────┘
▼
┌───────────────────┐
│  Draft Itinerary     │
└─────────┬───────────┘
▼
┌───────────────────┐
│ 👤 Human-in-the-Loop │  ← interrupt(); waits for approve / revise
└─────────┬───────────┘
├── Approve ──────────► Final Plan
└── Revise (feedback) ─► back to Itinerary Agent
▼
┌───────────────────┐
│ PostgreSQL Checkpoint │  (LangGraph state persistence, keyed by thread_id)
└───────────────────┘

````

**Why a Supervisor pattern instead of a fixed pipeline?** Not every request needs every agent — "give me all country flight info" only needs the Flight Agent, while a full trip request needs all five. The Supervisor inspects intent first and routes accordingly, which keeps responses faster and avoids irrelevant API calls (and API cost).

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+** — [Download](https://www.python.org/downloads/)
- **PostgreSQL 13+** — [Install](https://www.postgresql.org/download/) (or use Docker, see below)
- **API keys** (all have free tiers):
  - [Groq](https://console.groq.com/) — LLM inference
  - [Tavily](https://tavily.com/) — hotel/web search
  - [AviationStack](https://aviationstack.com/) — flight data

### 1. Clone & set up a virtual environment

````bash
git clone https://github.com/Rubal-code/TripMate-AI-A-Multi-Agent-Travel-Planner-with-Langgraph.git
cd TripMate-AI-A-Multi-Agent-Travel-Planner-with-Langgraph

python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

pip install -r requirements.txt
````

### 2. Configure environment variables

Create a `.env` file in the project root:

````env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/travel_db

# LLM & external APIs
GROQ_API_KEY=your_groq_api_key_here
AVIATIONSTACK_API_KEY=your_aviationstack_key_here
TAVILY_API_KEY=your_tavily_key_here

# Default departure airport (IATA code) used when the user doesn't specify one
DEFAULT_ORIGIN_IATA=DAC
````

### 3. Create the database

````bash
createdb travel_db
````

LangGraph's Postgres checkpointer will create the tables it needs automatically on first run.

### 4. Run the app

````bash
python app.py
````

Visit **[http://127.0.0.1:8000](http://127.0.0.1:8000)** — you should see the TripMate AI interface with the "Online" status pill lit up.

### Optional: Run with Docker

````bash
docker build -t tripmate-ai .
docker run -p 8000:8000 --env-file .env tripmate-ai
````

---

## 🖥️ Using the Interface

1. **Type a request** in plain English — e.g. *"Plan a complete 7 days Japan trip from Bangladesh including flights, hotels and sightseeing under 2 lakhs"* — or tap one of the quick-prompt chips (Japan Trip, Dubai Trip, Thailand Trip, Global Flights) to prefill the box.
2. Click **Generate Draft**. The **Execution Plan** panel appears, showing the Supervisor's reasoning and which agents (✈️ Flight, 🏨 Hotel, 🌦️ Weather, 💰 Budget, 🗓️ Itinerary) it selected, plus whether the guardrail passed.
3. A **draft itinerary** renders below. If the request needs approval, the **Review the draft itinerary** panel appears:
   * **Approve & Generate Final** — accepts the draft as-is and produces the polished final plan.
   * **Revise Using Feedback** — type feedback (e.g. *"reduce the hotel cost and add one free day"*) and the graph reroutes through the itinerary agent with your notes.
4. Once finalized, use **Copy** to grab the plan as text, or **Download PDF** to export a print-ready copy.

The conversation's `thread_id` is stored in `localStorage`, so refreshing the page keeps you on the same trip thread rather than starting over.

---

## 📡 API Reference

### `POST /api/travel`

Submit a new travel request or continue an existing thread.

````bash
curl -X POST http://127.0.0.1:8000/api/travel \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Plan a 5 days Dubai trip from Dhaka with flights, hotels and sightseeing.",
    "thread_id": null
  }'
````

**Response shape** (fields consumed by the frontend in `script.js`):

````json
{
  "success": true,
  "thread_id": "thread_abc123",
  "supervisor_reasoning": "This request needs flight, hotel, and itinerary planning...",
  "selected_agents": ["flight_agent", "hotel_agent", "itinerary_agent"],
  "guardrail_allowed": true,
  "requires_approval": true,
  "itinerary": "## Draft Itinerary\n...",
  "answer": "## Your Travel Plan\n..."
}
````

* `requires_approval: true` → the frontend shows the HITL approval panel using `itinerary` (or `answer`) as the draft.
* `requires_approval: false` → the frontend renders `answer` directly as the final plan.

### `POST /api/travel/approve`

Resume an interrupted graph after the user approves or requests revisions.

````bash
curl -X POST http://127.0.0.1:8000/api/travel/approve \
  -H "Content-Type: application/json" \
  -d '{
    "thread_id": "thread_abc123",
    "approved": false,
    "feedback": "Reduce the hotel budget and add one free day for shopping."
  }'
````

Returns the same shape as `/api/travel`, with the final (or re-drafted) `answer`.

---

## 🛠️ Project Structure

````
TripMate-AI-A-Multi-Agent-Travel-Planner-with-Langgraph/
├── app.py                          # FastAPI app & route handlers (/api/travel, /api/travel/approve)
├── backend.py                      # LangGraph graph: supervisor, agents, guardrails, HITL interrupt
├── custom_weather_mcp_server.py    # Custom MCP server exposing weather tools
├── mcp_client.py                   # MCP client wiring the weather server into the agent graph
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Container build definition
├── .dockerignore
├── .gitignore
├── LICENSE                         # MIT
├── static/
│   ├── style.css                   # Application styling (glassmorphism UI)
│   └── script.js                   # Frontend logic: draft/approve/revise flow, PDF export
├── templates/
│   └── index.html                  # Main single-page interface
└── excalidraw_files/                # Architecture/workflow diagrams (source files)
````

---

## 🔧 Configuration & Customization

### Change the default departure airport

````env
DEFAULT_ORIGIN_IATA=JFK   # New York, instead of the default DAC (Dhaka)
````

### Swap the LLM model

In `backend.py`, adjust the Groq model used by the agents:

````python
llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",  # or another Groq-hosted model
    temperature=0.7
)
````

### Add or modify an agent

Agents live in `backend.py` as LangGraph nodes. To add a new specialist (e.g. a car-rental agent):

1. Define the agent function and its system prompt in `backend.py`.
2. Register it as a node in the graph and add a routing condition in the Supervisor's decision logic.
3. Add its label to `AGENT_LABELS` in `static/script.js` so it renders correctly as a chip in the Execution Plan panel:

````javascript
const AGENT_LABELS = {
  flight_agent: "✈️ Flight Agent",
  hotel_agent: "🏨 Hotel Agent",
  weather_agent: "🌦️ Weather Agent",
  budget_agent: "💰 Budget Agent",
  itinerary_agent: "🗓️ Itinerary Agent",
  car_rental_agent: "🚗 Car Rental Agent"   // new agent
};
````

### Adjust the weather MCP server

`custom_weather_mcp_server.py` defines the MCP tool(s) exposed to the graph; `mcp_client.py` handles the connection. Point the client at a different MCP endpoint or add tools there if you want to swap the weather provider.

---

## 🚨 Troubleshooting

**Database connection error**

````
psycopg2.OperationalError: could not connect to server
````

* Confirm PostgreSQL is running: `pg_isready -h localhost`
* Double-check `DATABASE_URL` in `.env`
* Confirm the database exists: `psql -l | grep travel_db`

**API key / authentication error**

````
groq.error.AuthenticationError: Invalid API key
````

* Confirm the key is active in the [Groq console](https://console.groq.com/)
* Confirm `.env` is being loaded and has no stray spaces around `=`

**Graph seems stuck waiting for approval**

* This is expected — the graph uses LangGraph's `interrupt()` for the HITL step. It won't proceed to the final plan until `/api/travel/approve` is called with the same `thread_id`. If the UI's approval panel isn't showing, check the browser console for a failed `/api/travel` response.

**Port already in use**

````bash
lsof -i :8000 | grep LISTEN | awk '{print $2}' | xargs kill -9
````

---

## 📦 Core Dependencies

| Package | Purpose |
|---|---|
| `fastapi` | Web framework / API layer |
| `langgraph` | Multi-agent orchestration, checkpointing, HITL `interrupt()` |
| `langchain` / `langchain-groq` | LLM integration |
| `psycopg2-binary` | PostgreSQL driver for LangGraph checkpointing |
| `python-dotenv` | Environment variable loading |
| `tavily-python` | Hotel/web search |
| `requests` | HTTP client (AviationStack, misc APIs) |
| `mcp` | Model Context Protocol client/server for the weather agent |

See `requirements.txt` for the full, pinned list.

---

## 📚 Example Requests

````json
{ "message": "Plan a complete 7 days Japan trip from Bangladesh including flights, hotels and sightseeing under 2 lakhs." }
````

````json
{ "message": "Plan a 5 days Dubai trip from Dhaka with flights, hotels and sightseeing." }
````

````json
{ "message": "Plan a 7 days Thailand trip from Bangladesh with budget hotels and sightseeing." }
````

````json
{ "message": "Give me all country flight info." }
````

---

## 🤝 Contributing

1. Fork the repo and create a feature branch:

````bash
   git checkout -b feature/your-feature-name
````
2. Make your changes, keeping agent additions consistent with the Supervisor-routing pattern above.
3. Test locally against a real `.env` (or mocked API responses).
4. Commit and open a pull request describing what changed and why.

---

## 📄 License

Licensed under the **MIT License** — see [LICENSE](LICENSE) for details. Free to use, modify, and distribute, with attribution.

---

## 🙏 Acknowledgments

Built on the shoulders of:

* **[LangGraph](https://github.com/langchain-ai/langgraph)** — multi-agent orchestration and stateful, interruptible graphs
* **[LangChain](https://www.langchain.com/)** — LLM tooling and integrations
* **[Groq](https://groq.com/)** — fast LLM inference
* **[FastAPI](https://fastapi.tiangolo.com/)** — the web layer
* **[PostgreSQL](https://www.postgresql.org/)** — checkpoint persistence
* **[Model Context Protocol](https://modelcontextprotocol.io/)** — the weather agent's tool interface
* **AviationStack** & **Tavily** — real-world flight and search data

---

**Built with ❤️ using LangGraph, FastAPI, and a supervisor who actually delegates.**
````