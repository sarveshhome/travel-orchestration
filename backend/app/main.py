from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from backend.app.core.config import settings
from backend.app.core.database import Base, engine, get_db
from backend.app.models import Booking
from backend.app.memory import MemoryManager
from backend.app.rag import RagService
from backend.app.orchestrator import Orchestrator

Base.metadata.create_all(bind=engine)
memory, rag = MemoryManager(), RagService()
orchestrator = Orchestrator(rag, memory)

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    engine.dispose()
    if memory.redis:
        memory.redis.close()
    if rag.embedder.model:
        del rag.embedder.model

app = FastAPI(title="Agentic Travel Booking API", version="1.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.cors_origins.split(",")],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

class ChatInput(BaseModel):
    message: str = Field(min_length=1, max_length=5000)
    user_id: str = "demo-user"
    conversation_id: str = "default"
class IngestInput(BaseModel):
    directory: str = "rag_documents"
class SearchInput(BaseModel):
    query: str
    top_k: int = 4
class PrefInput(BaseModel):
    preferences: dict[str,str]

@app.get("/health")
def health(): return {"status":"ok","deepseek_configured":bool(settings.deepseek_api_key),"qdrant_ready":rag.ready}

@app.post("/api/chat")
async def chat(body: ChatInput, db: Session = Depends(get_db)):
    try: return await orchestrator.chat(body.message,body.user_id,body.conversation_id,db)
    except Exception as exc: raise HTTPException(500,detail=f"Orchestration error: {exc}")

@app.post("/api/rag/ingest")
def ingest(body: IngestInput):
    path=Path(body.directory)
    if not path.is_absolute(): path=Path.cwd()/path
    return {"ingested_chunks":rag.ingest(path),"qdrant_ready":rag.ready}

@app.post("/api/rag/search")
def search(body: SearchInput): return {"results":rag.search(body.query,body.top_k)}

@app.get("/api/users/{user_id}/preferences")
def get_prefs(user_id: str,db:Session=Depends(get_db)): return memory.preferences(db,user_id)

@app.put("/api/users/{user_id}/preferences")
def put_prefs(user_id:str,body:PrefInput,db:Session=Depends(get_db)):
    memory.save_preferences(db,user_id,body.preferences)
    return {"status":"saved","preferences":memory.preferences(db,user_id)}

@app.get("/api/bookings/{booking_id}")
def get_booking(booking_id:str,db:Session=Depends(get_db)):
    from sqlalchemy import select
    row=db.execute(select(Booking).where(Booking.booking_id==booking_id)).scalar_one_or_none()
    if not row: raise HTTPException(404,"Booking not found")
    return {"booking_id":row.booking_id,"status":row.status,"itinerary":row.itinerary_json}
