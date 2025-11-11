from sqlalchemy import Column, String, Float, ForeignKey, DateTime, Enum as SQLEnum, Index, JSON
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from app.shared.enums import PaymentStatus
from datetime import datetime

class Payment(Base):
    __tablename__ = "payments"

    id = Column(String, primary_key=True)
    booking_id = Column(String, ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False, index=True)
    payer_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(3), default="KES", nullable=False)
    provider = Column(String(50), nullable=False)  # "mpesa", "pesapal"
    status = Column(SQLEnum(PaymentStatus), default=PaymentStatus.PENDING, nullable=False, index=True)
    transaction_id = Column(String(255), unique=True, nullable=True, index=True)
    reference = Column(String(255), nullable=True)
    phone_number = Column(String(20), nullable=True)
    # Use non-reserved attribute name, keep DB column as `metadata`
    metadata_payload = Column("metadata", JSON, nullable=True)
    initiated_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    completed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    booking = relationship("Booking", back_populates="payments")
    payer = relationship("User", back_populates="payments")
    escrow = relationship("EscrowTransaction", back_populates="payment", uselist=False)
    webhook_events = relationship("WebhookEvent", back_populates="payment")

    __table_args__ = (
        Index('idx_payment_booking_status', 'booking_id', 'status'),
        Index('idx_payment_transaction_id', 'transaction_id'),
        Index('idx_payment_provider_status', 'provider', 'status'),
    )
