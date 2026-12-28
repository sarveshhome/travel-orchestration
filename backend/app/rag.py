import hashlib
from pathlib import Path
from qdrant_client import QdrantClient, models
from backend.app.core.config import settings

class Embeddings:
    def __init__(self):
        self.model = None
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(settings.embedding_model)
            self.size = self.model.get_sentence_embedding_dimension()
        except Exception:
            self.size = 384

    def encode(self, texts):
        if self.model: return self.model.encode(texts, normalize_embeddings=True).tolist()
        # Lightweight offline fallback, not a substitute for semantic embeddings.
        result = []
        for text in texts:
            vec = [0.0] * self.size
            for token in text.lower().split():
                vec[int(hashlib.sha256(token.encode()).hexdigest(), 16) % self.size] += 1
            norm = sum(x*x for x in vec) ** .5 or 1
            result.append([x/norm for x in vec])
        return result

class RagService:
    def __init__(self):
        self.embedder = Embeddings()
        self.client = QdrantClient(url=settings.qdrant_url, timeout=2)
        self.collection = settings.qdrant_collection
        self.ready = False
        self.local = []
        try:
            existing = [c.name for c in self.client.get_collections().collections]
            if self.collection not in existing:
                self.client.create_collection(collection_name=self.collection,
                    vectors_config=models.VectorParams(size=self.embedder.size, distance=models.Distance.COSINE))
            self.ready = True
        except Exception: pass

    def ingest(self, folder):
        docs = []
        for path in Path(folder).rglob("*"):
            if path.is_file() and path.suffix.lower() in {".txt", ".md", ".json"}:
                try: text = path.read_text(encoding="utf-8")
                except Exception: continue
                for n, start in enumerate(range(0, len(text), 750)):
                    docs.append({"text": text[start:start+900], "source": path.name, "chunk": n})
        self.local = docs
        vectors = self.embedder.encode([d["text"] for d in docs])
        if self.ready and docs:
            self.client.upsert(collection_name=self.collection, points=[
                models.PointStruct(id=i+1, vector=vectors[i], payload=docs[i]) for i in range(len(docs))])
        return len(docs)

    def search(self, query, top_k=4):
        if self.ready:
            try:
                hits = self.client.query_points(collection_name=self.collection,
                    query=self.embedder.encode([query])[0], limit=top_k, with_payload=True).points
                return [{"text": h.payload.get("text",""), "source": h.payload.get("source",""), "score": h.score} for h in hits]
            except Exception: pass
        terms = set(query.lower().split())
        ranked = []
        for d in self.local:
            score = len(terms & set(d["text"].lower().split()))
            if score: ranked.append({**d, "score": score})
        return sorted(ranked, key=lambda x:x["score"], reverse=True)[:top_k]
