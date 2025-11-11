from sqlalchemy import Column, String, Boolean, Integer, DateTime, JSON, Index
from app.infrastructure.database.session import Base
from datetime import datetime

class OutboxEvent(Base):
    __tablename__ = "outbox_events"

    id = Column(String, primary_key=True)
    event_type = Column(String(255), nullable=False, index=True)
    aggregate_id = Column(String, nullable=False, index=True)
    payload = Column(JSON, nullable=False)
    published = Column(Boolean, default=False, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    published_at = Column(DateTime, nullable=True)
    retry_count = Column(Integer, default=0, nullable=False)
    error_message = Column(String(512), nullable=True)

    __table_args__ = (
        Index('idx_outbox_unpublished', 'published', 'created_at'),
        Index('idx_outbox_event_type', 'event_type'),
    )
