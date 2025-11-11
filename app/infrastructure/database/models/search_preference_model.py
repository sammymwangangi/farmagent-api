from sqlalchemy import Column, String, ForeignKey, DateTime, Text, JSON, Index, Integer
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime

class SearchPreference(Base):
    __tablename__ = "search_preferences"

    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    search_query = Column(Text, nullable=False)
    filters = Column(JSON, nullable=True)
    selected_specialist_id = Column(String, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    result_count = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Relationships
    user = relationship("User", foreign_keys=[user_id])
    selected_specialist = relationship("User", foreign_keys=[selected_specialist_id])

    __table_args__ = (
        Index('idx_search_user_created', 'user_id', 'created_at'),
    )
