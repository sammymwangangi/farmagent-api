from sqlalchemy import Column, String, Float, ForeignKey, DateTime, Enum as SQLEnum, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime
import enum

class EscrowStatus(str, enum.Enum):
    PENDING = "pending"
    HELD = "held"
    RELEASED = "released"
    REFUNDED = "refunded"
    DISPUTED = "disputed"

class EscrowTransaction(Base):
    __tablename__ = "escrow_transactions"

    id = Column(String, primary_key=True)
    booking_id = Column(String, ForeignKey("bookings.id", ondelete="CASCADE"), unique=True, nullable=False)
    payment_id = Column(String, ForeignKey("payments.id", ondelete="CASCADE"), unique=True, nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String(3), default="KES", nullable=False)
    status = Column(SQLEnum(EscrowStatus), default=EscrowStatus.PENDING, nullable=False, index=True)
    held_at = Column(DateTime, nullable=True)
    released_at = Column(DateTime, nullable=True)
    released_to_id = Column(String, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    platform_fee = Column(Float, nullable=False)
    specialist_payout = Column(Float, nullable=False)
    auto_release_at = Column(DateTime, nullable=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    booking = relationship("Booking", back_populates="escrow")
    payment = relationship("Payment", back_populates="escrow")
    released_to = relationship("User")

    __table_args__ = (
        Index('idx_escrow_status', 'status'),
        Index('idx_escrow_auto_release', 'auto_release_at'),
        Index('idx_escrow_booking_id', 'booking_id'),
    )
