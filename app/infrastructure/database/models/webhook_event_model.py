from sqlalchemy import Column, String, Boolean, DateTime, JSON, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime

class WebhookEvent(Base):
    __tablename__ = "webhook_events"

    id = Column(String, primary_key=True)
    provider = Column(String(50), nullable=False, index=True)
    idempotency_key = Column(String(255), unique=True, nullable=False, index=True)
    event_type = Column(String(100), nullable=False)
    payment_id = Column(String, ForeignKey("payments.id", ondelete="SET NULL"), nullable=True)
    payload = Column(JSON, nullable=False)
    processed = Column(Boolean, default=False, nullable=False, index=True)
    processed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Relationships
    payment = relationship("Payment", back_populates="webhook_events")

    __table_args__ = (
        Index('idx_webhook_provider_key', 'provider', 'idempotency_key'),
        Index('idx_webhook_processed', 'processed', 'created_at'),
    )
