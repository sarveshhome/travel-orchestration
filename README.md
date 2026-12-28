# Agentic Travel Booking System

Local demo of a multi-agent travel assistant using React/Vite, FastAPI, DeepSeek-compatible tool calling, MCP, Qdrant RAG, Redis short-term memory and PostgreSQL long-term memory.

**Demo limitation:** flight, hotel, car, booking, payment and notification providers return mock data. No real booking or payment is made.

## Run with Docker
1. `cp .env.example .env`
2. Optionally add `DEEPSEEK_API_KEY` to `.env`. Without a key, deterministic demo mode is used.
3. `docker compose up --build`
4. Open http://localhost:5173 and API docs at http://localhost:8000/docs.

## Try
- `Find flights from Delhi to London`
- `Find a hotel and rental car in London`
- `What should I check about baggage policies?`

Ingest sample documents:
`curl -X POST http://localhost:8000/api/rag/ingest -H 'Content-Type: application/json' -d '{"directory":"rag_documents"}'`

## Architecture
React -> FastAPI Orchestrator -> DeepSeek LLM -> MCP-discovered tools -> MCP Client -> MCP Server -> mock travel tool handlers.
RAG is a separate knowledge path: documents -> chunks -> embeddings -> Qdrant -> retrieval -> augmented LLM context.
Redis stores expiring conversation history; PostgreSQL stores user preferences and bookings.

![Multi-Agent Travel Booking Architecture](docs/Multi-Agent_Travel_Booking_Architecture.png)



## Local development
Backend: `pip install -r backend/requirements.txt && uvicorn backend.app.main:app --reload`
Frontend: `cd frontend && npm install && npm run dev`
Use Python 3.12+, Node 20+, and local PostgreSQL/Redis/Qdrant, or Docker Compose.

This is a learning starter, not a production travel platform. Verify all travel information with providers.
