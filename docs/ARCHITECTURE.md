# Architecture
```mermaid
flowchart TD
 UI[React] --> API[FastAPI]
 API --> O[Travel Orchestrator]
 O --> L[DeepSeek LLM]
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
RAG retrieves knowledge; MCP invokes actions. The LLM chooses tools from MCP-discovered schemas. The orchestrator enforces confirmation guardrails and executes tool calls.
