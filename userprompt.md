# PROJECT: MULTI-AGENT AI TRAVEL BOOKING SYSTEM WITH MCP AND RAG

I want to build a complete enterprise-grade Agentic AI Travel Booking System using the architecture described below.

Act as a Principal Solution Architect and generate the entire project with working frontend, backend, AI orchestration, MCP integration, RAG, memory, databases, tests and Docker deployment.

Do not just explain the architecture. Generate the actual source code.

# 1. Business requirement

Build an AI-powered travel booking platform where users can communicate naturally with an AI travel assistant.

Example user request:

"Plan a 5-day trip from Delhi to London for two passengers. Find a suitable flight, a 4-star hotel, and a rental car. My preferred airline is British Airways."

The AI system should:

1. Understand the natural-language request.
2. Identify user intent.
3. Extract travel entities.
4. Retrieve user preferences from memory.
5. Retrieve relevant travel information using RAG.
6. Decide which specialized agents are required.
7. Discover available tools through MCP.
8. Select appropriate tools using LLM tool calling.
9. Execute tools through MCP Client and MCP Server.
10. Collect responses from specialized agents.
11. Present flight, hotel and car options.
12. Ask the user to confirm their selections.
13. Create the booking after confirmation.
14. Process a mock payment after explicit approval.
15. Send a booking confirmation.
16. Store relevant booking information and preferences in memory.
17. Generate a consolidated travel itinerary.

# 2. High-level architecture

Implement the following components.

## Frontend – React + Vite

Create an attractive, responsive travel booking interface.

Pages:

- Login/Register.
- Travel Assistant Chat.
- Flight Search.
- Hotel Search.
- Car Rental Search.
- Booking Details.
- Travel Itinerary.
- User Profile.
- Booking History.

The main page should provide a conversational AI interface.

Example:

User:
"Plan a trip to London for five days."

AI:
"Sure! I can help you plan your trip. What is your departure city and preferred travel date?"

Display:
- Chat messages.
- Typing indicator.
- Flight result cards.
- Hotel cards.
- Car rental cards.
- Booking summary.
- Confirmation controls.
- Itinerary timeline.

Use React components and reusable hooks.

## Backend – Python FastAPI

Create a modular backend with these modules:

- API Controllers.
- Application Services.
- Domain Models.
- Infrastructure.
- Repositories.
- AI Services.
- Agent Services.
- MCP Client.
- RAG Services.
- Memory Services.
- Guardrails.
- Configuration.

Use asynchronous APIs where appropriate.

# 3. AI orchestration architecture

Create the following architecture:

Travel Orchestrator Agent
    |
    |-- LLM Service (DeepSeek)
    |
    |-- NLP Processing
    |
    |-- Guardrails
    |
    |-- Tool Registry
    |
    |-- Memory Manager
    |       |-- Short-Term Memory (Redis)
    |       |-- Long-Term Memory (PostgreSQL)
    |
    |-- RAG Service
    |       |-- Embedding Model
    |       |-- Vector Database (Qdrant)
    |       |-- Retrieval
    |       |-- Context Augmentation
    |
    |-- MCP Client
            |
            v
        MCP Server
            |
            |-- Flight Tools
            |-- Hotel Tools
            |-- Car Tools
            |-- Booking Tools
            |-- Payment Tools
            |-- Notification Tools
            |-- RAG Search Tool
            |-- Memory Tools

# 4. DeepSeek LLM implementation

Create a reusable DeepSeek service.

Requirements:

- Configure DeepSeek API using environment variables.
- Support chat completion.
- Support tool/function calling.
- Support conversation history.
- Support structured responses.
- Handle multiple tool calls when returned by the model.
- Send tool execution results back to DeepSeek.
- Continue reasoning until the model returns a final response or the maximum tool-call limit is reached.
- Handle rate limits and API errors.
- Implement timeout and retry mechanisms.

Use the official compatible API contract and document the model configuration.

Environment variables:

DEEPSEEK_API_KEY=
DEEPSEEK_BASE_URL=
DEEPSEEK_MODEL=deepseek-chat

Do not put the API key in frontend code.

# 5. MCP Client and MCP Server

Create two independently runnable Python applications:

A. MCP Server

B. MCP Client

Use FastMCP and the official Python MCP SDK.

Implement MCP tool discovery dynamically.

The MCP Client should:

1. Connect to MCP Server.
2. Discover tools using list_tools().
3. Read tool names, descriptions and input schemas.
4. Convert MCP tool definitions into DeepSeek-compatible tool definitions.
5. Supply those tools to DeepSeek.
6. Receive tool-call instructions from DeepSeek.
7. Validate tool arguments.
8. Invoke the corresponding MCP tool using call_tool().
9. Receive the execution result.
10. Return the result to the orchestrator.
11. Allow the orchestrator to send results back to DeepSeek.

Create tools with actual working mock business logic.

Flight tools:
- search_flights
- get_flight_details

Hotel tools:
- search_hotels
- get_hotel_details

Car tools:
- search_cars
- get_car_details

Booking tools:
- create_booking
- retrieve_booking
- cancel_booking

Payment tools:
- process_payment

Notification tools:
- send_booking_confirmation

RAG tools:
- search_travel_knowledge

Memory tools:
- get_user_preferences
- save_user_preferences

IMPORTANT:

Demonstrate the entire tool-calling lifecycle.

Example:

User Request
    |
    v
Travel Orchestrator
    |
    v
DeepSeek LLM
    |
    v
LLM selects search_flights
    |
    v
Tool Registry validates tool availability
    |
    v
MCP Client
    |
    v
MCP Server
    |
    v
search_flights execution
    |
    v
Airline API / Mock Adapter
    |
    v
MCP Server returns result
    |
    v
MCP Client returns result
    |
    v
Travel Orchestrator
    |
    v
DeepSeek LLM receives tool result
    |
    v
Final response

Do not allow the LLM to directly execute business functions outside the controlled MCP execution pipeline.

# 6. Specialized AI agents

Implement separate agents.

## Flight Agent

Responsibilities:
- Search flights.
- Compare flight prices.
- Filter by airline.
- Check availability.
- Retrieve flight details.
- Support reservation.

## Hotel Agent

Responsibilities:
- Search hotels.
- Filter by location.
- Filter by star rating.
- Check availability.
- Compare prices.
- Retrieve hotel details.

## Car Rental Agent

Responsibilities:
- Search available cars.
- Filter vehicle categories.
- Compare rental prices.
- Check availability.

## Payment Agent

Responsibilities:
- Prepare payment request.
- Validate booking amount.
- Request user confirmation.
- Execute mock payment.
- Return payment status.

Never execute real financial transactions in this demonstration project.

## Notification Agent

Responsibilities:
- Generate booking confirmation.
- Generate email content.
- Generate SMS content.
- Provide notification status.

Use mock notification adapters.

# 7. RAG implementation

Build an end-to-end RAG pipeline.

Use Qdrant as the Vector Database and Sentence Transformers for embeddings.

Create a document ingestion pipeline.

Support:
- PDF.
- TXT.
- Markdown.
- JSON.

Example knowledge documents:

- Airline baggage policies.
- Airline cancellation policies.
- Hotel cancellation policies.
- Travel destination guides.
- Visa information.
- Airport information.
- Travel FAQs.

Implement the following process:

Document
   |
   v
Document Loader
   |
   v
Text Extraction
   |
   v
Text Cleaning
   |
   v
Chunking
   |
   v
Embedding Model
   |
   v
Qdrant Vector Database

Query process:

User Query
   |
   v
Embedding Generation
   |
   v
Vector Similarity Search
   |
   v
Relevant Document Chunks
   |
   v
Context Augmentation
   |
   v
DeepSeek LLM
   |
   v
Grounded Response

Implement:
- Document ingestion API.
- Document deletion API.
- Semantic search API.
- Metadata filtering.
- Similarity scores.
- Source document references.
- Configurable chunk size and overlap.
- Configurable retrieval top-k.

Ensure the application does not invent travel policies when documents are unavailable. It should communicate uncertainty and distinguish live availability from knowledge retrieved through RAG.

# 8. Memory implementation

Implement two separate memory mechanisms.

## Short-Term Memory – Redis

Store:
- Conversation ID.
- User ID.
- Recent messages.
- Current travel requirements.
- Current workflow state.
- Temporary tool results.

Implement:
- Save conversation.
- Retrieve conversation.
- Update conversation.
- Clear expired session.
- Configure TTL.

## Long-Term Memory – PostgreSQL

Store:
- User preferences.
- Preferred airlines.
- Preferred hotel categories.
- Seat preferences.
- Meal preferences.
- Previous booking records.
- Relevant travel history.

Implement:
- Save user preferences.
- Retrieve user preferences.
- Update user preferences.
- Retrieve booking history.
- Store completed bookings.

Use SQLAlchemy and proper repository patterns.

Do not save sensitive payment credentials or unnecessary personal information in memory.

# 9. Guardrails and security

Implement:

- JWT authentication.
- Password hashing.
- User authorization.
- Input validation.
- Prompt injection defenses.
- Tool authorization.
- Tool argument validation.
- Maximum tool-call iterations.
- Booking confirmation.
- Payment confirmation.
- Sensitive information masking.
- Rate limiting.
- Error handling.

Do not allow the LLM to bypass authorization or payment confirmation.

# 10. End-to-end execution scenarios

Implement and demonstrate these scenarios.

### Scenario 1: Flight Search

User:
"Find a flight from Delhi to London on 15 January."

Expected:
- NLP identifies source, destination and date.
- LLM selects search_flights.
- MCP Client invokes MCP Server.
- Flight tool returns available mock flights.
- LLM presents the results.

### Scenario 2: Multi-Agent Travel Planning

User:
"Plan a 5-day trip from Delhi to London. I need a flight, hotel and rental car."

Expected:
- Orchestrator identifies three requirements.
- Flight Agent searches flights.
- Hotel Agent searches hotels.
- Car Rental Agent searches cars.
- Results are aggregated.
- User sees one consolidated travel plan.

### Scenario 3: RAG

User:
"What is the baggage allowance for my airline?"

Expected:
- RAG searches Qdrant.
- Relevant airline policy documents are retrieved.
- Context is supplied to DeepSeek.
- LLM generates an answer with source references.

### Scenario 4: Memory

User:
"My preferred airline is British Airways."

Expected:
- System saves preference in PostgreSQL.
- Later, user says "Find a flight to London."
- Memory retrieves British Airways preference.
- LLM uses the preference in its search plan.

### Scenario 5: Booking

User:
"I want to book the second flight and the first hotel."

Expected:
- Retrieve selected options.
- Validate availability.
- Show booking summary.
- Request confirmation.
- Create booking after confirmation.
- Request payment approval.
- Process mock payment.
- Send confirmation.
- Save booking history.

### Scenario 6: Multi-turn Conversation

User:
"Plan my trip to London."

AI:
"What is your departure city?"

User:
"Delhi."

AI:
"What is your travel date?"

User:
"15 January."

Expected:
- Redis maintains session context.
- Missing information is collected.
- LLM understands the complete request.
- Orchestrator executes the workflow.

# 11. Frontend design

Create a modern, professional travel booking UI.

The home page should have:

- Header and navigation.
- Travel assistant chat panel.
- Flight, Hotel and Car shortcuts.
- Travel search form.
- AI-generated travel recommendations.
- Booking status.
- Itinerary view.

The chat interface must support:
- User messages.
- Assistant messages.
- Tool execution status.
- Loading indicators.
- Structured search results.
- Booking confirmation buttons.
- Error messages.

Use a clean, responsive layout.

# 12. Complete folder structure

Before coding, design the complete folder structure.

Separate:

frontend/
backend/
mcp_server/
rag_documents/
docker/
tests/
docs/

Inside backend, separate:

api/
core/
domain/
application/
infrastructure/
agents/
orchestrator/
llm/
mcp/
rag/
memory/
guardrails/
repositories/
schemas/
models/

Provide a complete and consistent folder structure.

# 13. Docker and local execution

Create Dockerfiles and docker-compose.yml.

Services should include:

- Frontend.
- FastAPI backend.
- MCP Server.
- PostgreSQL.
- Redis.
- Qdrant.

Provide:

- .env.example.
- requirements.txt or pyproject.toml.
- package.json.
- Database migration setup.
- Initial database seed.
- RAG document ingestion command.
- Docker Compose commands.
- Local development commands.

The project should work locally with mock external travel providers and a configured DeepSeek API key.

# 14. Testing

Write actual tests for:

- DeepSeek integration using mocks.
- MCP tool discovery.
- MCP tool invocation.
- Tool Registry.
- Flight Agent.
- Hotel Agent.
- Car Rental Agent.
- RAG document ingestion.
- Vector similarity search.
- Redis memory.
- PostgreSQL memory.
- Guardrails.
- Booking workflow.
- Payment confirmation.
- FastAPI endpoints.

# 15. Deliverables

Generate all source files, including:

1. Complete React frontend.
2. Complete FastAPI backend.
3. Complete DeepSeek integration.
4. Complete Travel Orchestrator.
5. Complete specialized agents.
6. Complete MCP Server.
7. Complete MCP Client.
8. Complete Tool Registry.
9. Complete RAG pipeline.
10. Complete Qdrant integration.
11. Complete Redis memory.
12. Complete PostgreSQL long-term memory.
13. Complete Guardrails.
14. Complete authentication.
15. Complete Docker setup.
16. Complete tests.
17. Complete documentation.

# 16. Implementation instructions

Do not generate the entire project as one enormous code snippet.

Follow this order:

PHASE 1: Architecture and folder structure.

PHASE 2: Backend foundation and database configuration.

PHASE 3: DeepSeek LLM integration.

PHASE 4: MCP Server and tools.

PHASE 5: MCP Client and dynamic Tool Registry.

PHASE 6: Travel Orchestrator and specialized agents.

PHASE 7: RAG pipeline and Qdrant.

PHASE 8: Short-Term and Long-Term Memory.

PHASE 9: Guardrails and security.

PHASE 10: React frontend.

PHASE 11: End-to-end integration.

PHASE 12: Docker, tests and documentation.

For every phase:

- Explain what is being implemented.
- Show the exact folder structure changes.
- Generate complete source code for every file.
- Explain important design decisions.
- Provide commands to install and run.
- Verify integration with previous phases.
- Provide a checklist of completed files.
- Provide the next implementation phase.

If output length is exceeded, stop at a complete file boundary and wait for my CONTINUE command.

Maintain implementation continuity. Do not regenerate completed files unless a change is necessary.

# FINAL EXPECTATION

I want to build and run this project on my local machine.

The final application must demonstrate:

1. Agentic AI reasoning through DeepSeek.
2. NLP and intent recognition.
3. Dynamic tool discovery.
4. MCP Client and MCP Server communication.
5. Multi-agent task delegation.
6. RAG with Qdrant Vector Database.
7. Short-Term and Long-Term Memory.
8. Guardrails and secure execution.
9. Multi-turn conversations.
10. End-to-end travel booking.

Start with PHASE 1. First provide the complete architecture, Mermaid diagrams, folder structure and implementation plan. Do not skip directly to coding.