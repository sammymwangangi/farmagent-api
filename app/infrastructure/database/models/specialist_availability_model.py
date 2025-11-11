from sqlalchemy import Column, String, Date, Boolean, DateTime, JSON, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime

class SpecialistAvailability(Base):
    __tablename__ = "specialist_availabilities"

    id = Column(String, primary_key=True)
    specialist_id = Column(String, ForeignKey("specialist_profiles.id", ondelete="CASCADE"), nullable=False, index=True)
    date = Column(Date, nullable=False, index=True)
    available_slots = Column(JSON, nullable=False)  # [{"start": "09:00", "end": "10:00"}]
    is_available = Column(Boolean, default=True, nullable=False)
    notes = Column(String(512), nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    specialist = relationship("SpecialistProfile", back_populates="availabilities")

    __table_args__ = (
        Index('idx_availability_specialist_date', 'specialist_id', 'date'),
        Index('idx_availability_date', 'date'),
    )
