# API
- GET `/health`
- POST `/api/chat`: `{"message":"Find flights from Delhi to London","user_id":"demo-user","conversation_id":"c1"}`
- POST `/api/rag/ingest`: `{"directory":"rag_documents"}`
- POST `/api/rag/search`: `{"query":"baggage policy","top_k":3}`
- GET `/api/users/{user_id}/preferences`
- PUT `/api/users/{user_id}/preferences`: `{"preferences":{"preferred_airline":"British Airways"}}`
