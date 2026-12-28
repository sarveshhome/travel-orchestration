import json
from redis import Redis
from sqlalchemy import select
from backend.app.core.config import settings
from backend.app.models import UserPreference

class MemoryManager:
    def __init__(self):
        try:
            self.redis = Redis.from_url(settings.redis_url, decode_responses=True, socket_connect_timeout=1)
            self.redis.ping()
        except Exception:
            self.redis = None

    def history(self, conversation_id):
        if not self.redis: return []
        try:
            value = self.redis.get("conversation:" + conversation_id)
            return json.loads(value) if value else []
        except Exception: return []

    def save_history(self, conversation_id, history):
        if self.redis:
            try: self.redis.setex("conversation:" + conversation_id, 86400, json.dumps(history[-20:]))
            except Exception: pass

    def preferences(self, db, user_id):
        rows = db.execute(select(UserPreference).where(UserPreference.user_id == user_id)).scalars().all()
        return {r.preference_key: r.preference_value for r in rows}

    def save_preferences(self, db, user_id, values):
        for key, value in values.items():
            row = db.execute(select(UserPreference).where(UserPreference.user_id == user_id,
                UserPreference.preference_key == key)).scalar_one_or_none()
            if row: row.preference_value = str(value)
            else: db.add(UserPreference(user_id=user_id, preference_key=key, preference_value=str(value)))
        db.commit()
