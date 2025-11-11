from sqlalchemy import Column, String, Float, JSON, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime

class AIMatchScore(Base):
    __tablename__ = "ai_match_scores"

    id = Column(String, primary_key=True)
    farmer_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    specialist_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    score = Column(Float, nullable=False)
    factors = Column(JSON, nullable=True)
    expires_at = Column(DateTime, nullable=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Relationships
    farmer = relationship("User", foreign_keys=[farmer_id])
    specialist = relationship("User", foreign_keys=[specialist_id])

    __table_args__ = (
        Index('idx_match_farmer_specialist', 'farmer_id', 'specialist_id'),
        Index('idx_match_score', 'score'),
    )
