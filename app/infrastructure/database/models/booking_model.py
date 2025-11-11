from sqlalchemy import Column, String, Float, ForeignKey, DateTime, Text, Enum as SQLEnum, Index
from sqlalchemy.orm import relationship
from geoalchemy2 import Geography
from app.infrastructure.database.session import Base
from app.shared.enums import BookingStatus, ServiceType
from datetime import datetime

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(String, primary_key=True)
    farmer_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    specialist_id = Column(String, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)

    # Business-facing descriptors
    service_category = Column(String(255), nullable=False)  # e.g., "pest_control", "soil_test"
    service_type = Column(SQLEnum(ServiceType), nullable=False, default=ServiceType.INSTANT)  # instant | result_based
    service_description = Column(Text, nullable=False)

    # Location & scheduling
    location = Column(Geography(geometry_type='POINT', srid=4326), nullable=False)
    address = Column(Text, nullable=True)
    scheduled_at = Column(DateTime, nullable=False, index=True)

    # State & amounts
    status = Column(SQLEnum(BookingStatus), default=BookingStatus.DRAFT, nullable=False, index=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(3), default="KES", nullable=False)
    notes = Column(Text, nullable=True)

    # Completion & validation
    completed_at = Column(DateTime, nullable=True)
    validation_deadline = Column(DateTime, nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    farmer = relationship("User", foreign_keys=[farmer_id], back_populates="bookings_as_farmer")
    specialist = relationship("User", foreign_keys=[specialist_id], back_populates="bookings_as_specialist")
    payments = relationship("Payment", back_populates="booking")
    escrow = relationship("EscrowTransaction", back_populates="booking", uselist=False)
    reviews = relationship("Review", back_populates="booking")
    service_location = relationship("ServiceLocation", back_populates="booking", uselist=False)
    dispute = relationship("Dispute", back_populates="booking", uselist=False)
    audit_logs = relationship("AuditLog", back_populates="booking")

    __table_args__ = (
        Index('idx_booking_farmer_status', 'farmer_id', 'status'),
        Index('idx_booking_specialist_status', 'specialist_id', 'status'),
        Index('idx_booking_scheduled_at', 'scheduled_at'),
        Index('idx_booking_location', 'location', postgresql_using='gist'),
        Index('idx_booking_status_created', 'status', 'created_at'),
        Index('idx_booking_category', 'service_category'),
        Index('idx_booking_type', 'service_type'),
    )
