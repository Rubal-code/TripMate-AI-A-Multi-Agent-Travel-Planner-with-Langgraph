# ✈️ TripMate AI — Intelligent Multi-Agent Travel Planner

> **Turn natural language into perfectly planned trips.** TripMate AI orchestrates multiple AI agents to research flights, discover hotels, and craft day-by-day itineraries—all from a single conversation.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688)](https://fastapi.tiangolo.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Latest-121212)](https://github.com/langchain-ai/langgraph)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13%2B-336791)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](#license)

---

## 🎯 Why TripMate AI?

Planning a trip shouldn't require five browser tabs, three spreadsheets, and endless scrolling. 

**Traditional trip planning:**
```
Google Flights → Booking.com → TripAdvisor → Google Maps → Spreadsheet ❌
```

**With TripMate AI:**
```
"Plan a 3-day trip to Tokyo with a $1200 budget" → Intelligent multi-agent workflow → Comprehensive travel plan ✅
```

TripMate AI reimagines travel planning by combining specialized AI agents that work in concert:
- 🛫 **Flight Agent** — Finds optimal flights using real aviation data
- 🏨 **Hotel Agent** — Discovers accommodations matching your preferences
- 🗺️ **Itinerary Agent** — Creates day-by-day plans with activities & logistics
- 📋 **Response Agent** — Synthesizes everything into a polished travel guide

All powered by **LangGraph's agentic orchestration**, **LangChain's integrations**, and **Groq's lightning-fast LLMs**.

---

## ✨ Key Features

| Feature | Details |
|---------|---------|
| 🤖 **Multi-Agent Orchestration** | Specialized agents collaborate via LangGraph for smarter planning |
| 🔍 **Real Flight Data** | Live flight searches using AviationStack API |
| 🏩 **Smart Hotel Matching** | AI-powered hotel discovery with Tavily search |
| 📅 **Structured Itineraries** | Hour-by-hour breakdowns with activities, dining, and transit |
| 💬 **Natural Language Input** | Just describe your trip—let AI handle the complexity |
| 💾 **Persistent Memory** | PostgreSQL-backed conversation history for context awareness |
| ⚡ **Lightning Fast** | Groq's optimized LLMs deliver instant responses |
| 🎨 **Clean Web Interface** | Responsive HTML/CSS/JS frontend—no heavy frameworks needed |
| 🔐 **Production Ready** | FastAPI backend with error handling and state management |

---

## 🚀 Quick Start

### Prerequisites

Ensure you have these installed and configured:

- **Python 3.10+** — [Download](https://www.python.org/downloads/)
- **PostgreSQL 13+** — [Install](https://www.postgresql.org/download/)
- **API Keys** (free or paid tiers available):
  - [Groq](https://console.groq.com/) — LLM inference
  - [Tavily](https://tavily.com/) — Web search for hotels
  - [AviationStack](https://aviationstack.com/) — Flight data

### 1️⃣ Clone & Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/tripmate-ai.git
cd tripmate-ai

# Create virtual environment
python -m venv .venv
source .venv/bin/activate    # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2️⃣ Configure Environment

Create a `.env` file in the project root:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/travel_db

# LLM & APIs
GROQ_API_KEY=your_groq_api_key_here
AVIATIONSTACK_API_KEY=your_aviationstack_key_here
TAVILY_API_KEY=your_tavily_key_here

# Default origin airport (IATA code)
DEFAULT_ORIGIN_IATA=DAC
```

**Don't have API keys?**
- Groq: Sign up at [console.groq.com](https://console.groq.com/) (free tier includes generous limits)
- Tavily: Get a free tier at [tavily.com](https://tavily.com/)
- AviationStack: Register at [aviationstack.com](https://aviationstack.com/)

### 3️⃣ Initialize Database

```bash
# Create PostgreSQL database
createdb travel_db

# Run migrations (if using SQLAlchemy/Alembic)
# alembic upgrade head
```

### 4️⃣ Run the Application

```bash
python app.py
```

The app will start at **http://127.0.0.1:8000/**

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Press CTRL+C to quit
```

---

## 🏗️ Architecture & Workflow

### System Diagram

```
User Input (Natural Language)
        ↓
    LangGraph Coordinator
    ├─→ Flight Agent (AviationStack)
    ├─→ Hotel Agent (Tavily Search)
    ├─→ Itinerary Agent (Reasoning)
    └─→ Response Agent (Formatting)
        ↓
    PostgreSQL (State Persistence)
        ↓
    Formatted Travel Plan (Output)
```

### Multi-Agent Flow

**Step 1: Request Parsing**
User submits: *"3-day trip to Tokyo, $1200 budget, March 15-18, prefer luxury hotels"*

**Step 2: Parallel Agent Execution**
- **Flight Agent** queries AviationStack for flights matching dates & budget
- **Hotel Agent** searches Tavily for luxury accommodations in Tokyo
- These run concurrently for speed

**Step 3: Itinerary Generation**
The Itinerary Agent synthesizes flight times, hotel locations, and available time to build:
- Day 1: Arrival → Hotel check-in → Evening exploration
- Day 2: Full-day sightseeing itinerary
- Day 3: Final activities → Airport transfer

**Step 4: Response Formatting**
The Response Agent packages everything into a polished, readable travel guide with:
- Flight details & booking links
- Hotel options with ratings
- Day-by-day breakdown with maps & recommendations

**Step 5: Persistence**
Entire conversation & plan saved to PostgreSQL for future reference

---

## 📡 API Reference

### Health Check

```bash
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Submit Travel Request

```bash
POST /api/travel
Content-Type: application/json

{
  "message": "Plan a 5-day trip to Paris with a budget of $2000"
}
```

**Example Request:**
```bash
curl -X POST http://127.0.0.1:8000/api/travel \
  -H "Content-Type: application/json" \
  -d '{
    "message": "I want to visit Bali for 7 days in July. I have a $1500 budget and prefer beachside resorts."
  }'
```

**Response:**
```json
{
  "trip_id": "trip_abc123xyz",
  "status": "success",
  "itinerary": {
    "destination": "Bali, Indonesia",
    "duration": "7 days",
    "dates": "July 1-8",
    "budget": "$1500",
    "flights": [
      {
        "airline": "Garuda Indonesia",
        "departure": "2024-07-01 14:30",
        "arrival": "2024-07-02 09:15",
        "price": "$450"
      }
    ],
    "hotels": [
      {
        "name": "Beachfront Bungalows",
        "rating": "4.8/5",
        "price_per_night": "$65",
        "total_stay": "$455"
      }
    ],
    "daily_plan": [
      {
        "day": 1,
        "title": "Arrival & Settlement",
        "activities": [
          "Land at Ngurah Rai Airport",
          "Hotel check-in",
          "Sunset dinner at beach"
        ]
      }
    ]
  }
}
```

### Query Conversation History

```bash
GET /api/trips/{trip_id}
```

---

## 🛠️ Project Structure

```
tripmate-ai/
├── app.py                      # FastAPI application & route handlers
├── backend.py                  # LangGraph workflow & agent definitions
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── static/
│   ├── style.css              # Application styling
│   └── script.js              # Frontend interactivity
├── templates/
│   ├── index.html             # Main interface
│   └── result.html            # Trip results display
└── tools/
    ├── flights.py             # AviationStack integration
    └── search.py              # Tavily search wrapper
```

---

## 🔧 Configuration & Customization

### Modify Default Origin Airport

Edit `.env`:
```env
DEFAULT_ORIGIN_IATA=JFK  # New York
```

### Adjust LLM Model

In `backend.py`, change the Groq model:
```python
llm = ChatGroq(
    model_name="mixtral-8x7b-32768",  # or "gemma-7b-it", etc.
    temperature=0.7
)
```

### Customize Agent Prompts

In `backend.py`, modify agent system prompts to change behavior:
```python
flight_agent_prompt = """You are an expert travel agent specializing in flight research.
For each trip request, you should:
1. Identify departure and arrival airports
2. Check flight availability and prices
3. Consider layovers and total travel time
..."""
```

---

## 🚨 Troubleshooting

### Database Connection Error

```
psycopg2.OperationalError: could not connect to server
```

**Solution:**
- Verify PostgreSQL is running: `pg_isready -h localhost`
- Check `DATABASE_URL` in `.env`
- Ensure database exists: `psql -l | grep travel_db`

### API Key Validation Failed

```
groq.error.AuthenticationError: Invalid API key
```

**Solution:**
- Verify key is active at [console.groq.com](https://console.groq.com/)
- Ensure `.env` is loaded: `python -c "from dotenv import load_dotenv; load_dotenv(); print(os.getenv('GROQ_API_KEY'))"`
- No extra spaces in `.env`: `GROQ_API_KEY=abc123` (not `GROQ_API_KEY = abc123`)

### LangGraph Workflow Timeout

```
TimeoutError: Agent workflow exceeded max execution time
```

**Solution:**
- Increase timeout in `backend.py`:
  ```python
  config = {"recursion_limit": 50}  # Increase from default 25
  ```
- Check API response times with `curl -w "@curl-format.txt"`

### Port Already in Use

```
Address already in use: ('127.0.0.1', 8000)
```

**Solution:**
```bash
# Kill existing process
lsof -i :8000 | grep LISTEN | awk '{print $2}' | xargs kill -9

# Or use different port
python app.py --port 8001
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `FastAPI` | ≥0.100 | Web framework |
| `LangGraph` | Latest | Agent orchestration |
| `LangChain` | ≥0.1 | LLM integrations |
| `Groq` | Latest | LLM inference |
| `psycopg2-binary` | ≥2.9 | PostgreSQL driver |
| `python-dotenv` | ≥1.0 | Environment management |
| `tavily-python` | Latest | Web search API |
| `requests` | ≥2.31 | HTTP client |

See `requirements.txt` for complete list with pinned versions.

---

## 🧪 Testing

Run the test suite:

```bash
pytest tests/ -v

# With coverage
pytest tests/ --cov=. --cov-report=html
```

Test a single endpoint:

```bash
python -m pytest tests/test_api.py::test_travel_endpoint -v
```

---

## 📚 Examples

### Example 1: Beach Getaway

```json
{
  "message": "I want a relaxing 5-day beach vacation to the Caribbean in August, budget $3000. I prefer all-inclusive resorts."
}
```

**Generated Output:**
- Flights to Cancun with 2 options
- 3 all-inclusive resort recommendations
- Beach day itinerary
- Snorkeling & water sports suggestions

### Example 2: European City Tour

```json
{
  "message": "Plan a 10-day backpacking trip through Europe visiting Paris, Amsterdam, and Berlin. Budget $1500 total."
}
```

**Generated Output:**
- Multi-leg flight itinerary
- Budget-friendly hostel recommendations
- Day-by-day city exploration guide
- Local transport options

### Example 3: Adventure Trip

```json
{
  "message": "I want to trek Machu Picchu, Peru for 6 days in November. I'm experienced with hiking and have a $2500 budget."
}
```

**Generated Output:**
- Flights to Lima & Cusco
- Reputable lodge recommendations
- Acclimatization schedule
- Trail maps and difficulty ratings

---

## 🤝 Contributing

We love contributions! Here's how to get started:

### 1. Fork & Clone

```bash
git clone https://github.com/yourusername/tripmate-ai.git
cd tripmate-ai
git checkout -b feature/your-feature-name
```

### 2. Create a Feature Branch

```bash
git checkout -b feature/add-car-rental-agent
```

### 3. Make Changes & Test

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Format code
black .

# Run linter
flake8 .

# Run tests
pytest tests/
```

### 4. Commit & Push

```bash
git add .
git commit -m "Add car rental agent for complete trip planning"
git push origin feature/add-car-rental-agent
```

### 5. Open a Pull Request

Describe your changes, reference any issues, and we'll review!

---

## 🎓 Want to Learn More?

- **LangGraph Documentation:** [langchain.com/docs/langgraph](https://langchain.com/docs/langgraph)
- **LangChain Agents:** [python.langchain.com/docs/agents](https://python.langchain.com/docs/agents)
- **FastAPI Tutorial:** [fastapi.tiangolo.com/tutorial](https://fastapi.tiangolo.com/tutorial)
- **Groq API Docs:** [console.groq.com/docs](https://console.groq.com/docs)

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

You're free to use, modify, and distribute this project for personal and commercial purposes with attribution.

---

## 🙏 Acknowledgments

TripMate AI stands on the shoulders of giants:

- **LangGraph** — For making multi-agent orchestration elegant and scalable
- **LangChain** — For the comprehensive ecosystem of LLM tools
- **Groq** — For blazingly fast LLM inference
- **FastAPI** — For the modern, intuitive web framework
- **PostgreSQL** — For reliable data persistence
- **AviationStack & Tavily** — For real-world data integration

Special thanks to the open-source community for inspiration, feedback, and collaborative spirit.

---

## 🌟 Support

Having trouble? We're here to help!

- 📝 **Open an Issue:** [github.com/yourusername/tripmate-ai/issues](https://github.com/yourusername/tripmate-ai/issues)
- 💬 **Discussions:** [github.com/yourusername/tripmate-ai/discussions](https://github.com/yourusername/tripmate-ai/discussions)
- 📧 **Email:** support@tripmate-ai.com

---

## 🚀 Roadmap

- [ ] Multi-language support (Spanish, French, Mandarin)
- [ ] Activity recommendation engine with user preferences
- [ ] Budget breakdown by category (flights, hotels, dining, activities)
- [ ] Integration with Google Calendar for trip blocking
- [ ] Mobile app (React Native)
- [ ] Real-time flight price alerts
- [ ] User authentication & trip saving
- [ ] Social sharing of trip plans

---

**Built with ❤️ by the TripMate AI community**

*Made your next trip unforgettable with AI-powered planning.*