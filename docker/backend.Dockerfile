FROM python:3.12-slim
WORKDIR /app
ENV PYTHONPATH=/app PYTHONUNBUFFERED=1
COPY backend/requirements.txt /app/backend/requirements.txt
RUN pip install --no-cache-dir -r /app/backend/requirements.txt
COPY backend /app/backend
COPY mcp_server /app/mcp_server
COPY rag_documents /app/rag_documents
CMD ["uvicorn","backend.app.main:app","--host","0.0.0.0","--port","8000"]
