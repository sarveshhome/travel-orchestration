from sqlalchemy import Column, Integer, String, Text, DateTime, func
from backend.app.core.database import Base

class UserPreference(Base):
    __tablename__ = "user_preferences"
    id = Column(Integer, primary_key=True)
    user_id = Column(String(100), index=True, nullable=False)
    preference_key = Column(String(100), nullable=False)
    preference_value = Column(Text, nullable=False)

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True)
    booking_id = Column(String(40), unique=True, index=True, nullable=False)
    user_id = Column(String(100), index=True, nullable=False)
    itinerary_json = Column(Text, nullable=False)
    status = Column(String(30), default="CONFIRMED")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
