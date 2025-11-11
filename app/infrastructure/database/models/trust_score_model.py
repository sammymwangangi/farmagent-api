from sqlalchemy import Column, String, Float, Integer, ForeignKey, DateTime, Enum as SQLEnum, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime
import enum

class ConfidenceLevel(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class TrustScore(Base):
    __tablename__ = "trust_scores"

    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    score = Column(Float, nullable=False, index=True)  # 0.0..1.0
    total_bookings = Column(Integer, default=0, nullable=False)
    completed_bookings = Column(Integer, default=0, nullable=False)
    cancelled_bookings = Column(Integer, default=0, nullable=False)
    disputes = Column(Integer, default=0, nullable=False)
    avg_rating = Column(Float, nullable=True)
    avg_response_hours = Column(Float, nullable=True)
    confidence_level = Column(SQLEnum(ConfidenceLevel), default=ConfidenceLevel.LOW, nullable=False)
    calculated_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Relationships
    user = relationship("User", back_populates="trust_score")

    __table_args__ = (
        Index('idx_trust_score_user', 'user_id'),
        Index('idx_trust_score_value', 'score'),
    )
