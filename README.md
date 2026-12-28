# Agentic Travel Booking System

Local demo of a multi-agent travel assistant using React/Vite, FastAPI, DeepSeek/Cohere LLM tool calling, MCP, Qdrant RAG, Redis short-term memory, and PostgreSQL long-term memory.

**Demo limitation:** flight, hotel, car, booking, payment, and notification providers return mock data. No real booking or payment is made.

## Stack

| Layer | Technology |
|---|---|
| Frontend | React + Vite + TypeScript |
| Backend | FastAPI (Python 3.12+) |
| LLM | Cohere `command-r-plus` or DeepSeek `deepseek-chat` |
| Tool protocol | MCP (stdio) |
| RAG | Qdrant + `sentence-transformers/all-MiniLM-L6-v2` |
| Short-term memory | Redis 7 |
| Long-term memory | PostgreSQL 16 |

## Run with Docker

```bash
cp .env.example .env
# Optionally add COHERE_API_KEY or DEEPSEEK_API_KEY to .env
# Without a key, deterministic demo mode is used
docker compose up --build
```

- Frontend: http://localhost:5173
- API docs: http://localhost:8000/docs

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `COHERE_API_KEY` | — | Cohere key (takes priority over DeepSeek) |
| `COHERE_MODEL` | `command-r-plus-08-2024` | Cohere model |
| `DEEPSEEK_API_KEY` | — | DeepSeek key (used if Cohere not set) |
| `DEEPSEEK_BASE_URL` | `https://api.deepseek.com` | DeepSeek endpoint |
| `DEEPSEEK_MODEL` | `deepseek-chat` | DeepSeek model |
| `DATABASE_URL` | `sqlite:///./travel_demo.db` | SQLAlchemy DB URL |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis connection URL |
| `QDRANT_URL` | `http://localhost:6333` | Qdrant endpoint |
| `QDRANT_COLLECTION` | `travel_knowledge` | Qdrant collection name |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Embedding model |
| `CORS_ORIGINS` | `http://localhost:5173` | Allowed CORS origins |
| `MAX_TOOL_ITERATIONS` | `5` | Max LLM tool-call iterations |

## API Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/chat` | Send a chat message |
| POST | `/api/rag/ingest` | Ingest documents into Qdrant |
| POST | `/api/rag/search` | Semantic search |
| GET | `/api/users/{user_id}/preferences` | Get user preferences |
| PUT | `/api/users/{user_id}/preferences` | Save user preferences |
| GET | `/api/bookings/{booking_id}` | Get booking by ID |

## Try It

```
Find flights from Delhi to London
Find a hotel and rental car in London
What should I check about baggage policies?
```

Ingest sample documents:
```bash
curl -X POST http://localhost:8000/api/rag/ingest \
  -H 'Content-Type: application/json' \
  -d '{"directory":"rag_documents"}'
```

## Architecture

React → FastAPI Orchestrator → LLM (Cohere/DeepSeek) → MCP-discovered tools → MCP Client → MCP Server → mock travel tool handlers.

RAG is a separate knowledge path: documents → chunks → embeddings → Qdrant → retrieval → augmented LLM context.

Redis stores expiring conversation history; PostgreSQL stores user preferences and bookings.

![Multi-Agent Travel Booking Architecture](docs/Multi-Agent_Travel_Booking_Architecture.png)

```mermaid
flowchart TD
  UI[React] --> API[FastAPI]
  API --> O[Travel Orchestrator]
  O --> L[LLM - Cohere / DeepSeek]
  O --> REG[Dynamic MCP Tool Registry]
  REG --> C[MCP Client]
  C <-->|MCP stdio| S[MCP Server]
  S --> T[Flight / Hotel / Car / Booking / Payment tools]
  O --> RAG[RAG retrieval]
  RAG --> Q[(Qdrant)]
  O --> M[Memory Manager]
  M --> REDIS[(Redis short-term)]
  M --> PG[(PostgreSQL long-term)]
```

## Project Structure

```
travel-orchestration/
├── backend/
│   └── app/
│       ├── core/          # Config, database engine
│       ├── main.py        # FastAPI app & lifespan
│       ├── orchestrator.py
│       ├── mcp_client.py
│       ├── memory.py      # Redis + PostgreSQL memory
│       ├── rag.py         # Qdrant RAG service
│       └── models.py
├── frontend/              # React + Vite + TypeScript
├── mcp_server/            # MCP stdio server & tool handlers
├── rag_documents/         # Sample knowledge base documents
├── docker/                # Dockerfiles
├── docs/                  # Architecture & API docs
├── docker-compose.yml
└── .env.example
```

## Local Development

**Backend**
```bash
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload
```

**Frontend**
```bash
cd frontend && npm install && npm run dev
```

Requires Python 3.12+, Node 20+, and running PostgreSQL, Redis, and Qdrant instances (or use Docker Compose).

---

This is a learning starter, not a production travel platform. Verify all travel information with providers.
