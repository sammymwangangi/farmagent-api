from sqlalchemy import Column, String, Float, Integer, ForeignKey, Boolean, DateTime, Text, JSON, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime

class SpecialistProfile(Base):
    __tablename__ = "specialist_profiles"

    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    specialization = Column(String(255), nullable=False, index=True)
    bio = Column(Text, nullable=True)
    years_experience = Column(Integer, nullable=True)
    service_radius_km = Column(Float, default=50.0, nullable=False)
    hourly_rate = Column(Float, nullable=True)
    certification_url = Column(String(512), nullable=True)
    license_number = Column(String(100), nullable=True)
    availability_hours = Column(JSON, nullable=True)  # e.g., {"monday": ["09:00-17:00"], ...}
    is_premium = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="specialist_profile")
    availabilities = relationship("SpecialistAvailability", back_populates="specialist")

    __table_args__ = (
        Index('idx_specialist_specialization', 'specialization'),
        Index('idx_specialist_user_id', 'user_id'),
        Index('idx_specialist_created', 'created_at'),
    )
