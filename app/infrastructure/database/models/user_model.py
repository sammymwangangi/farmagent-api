from sqlalchemy import Column, String, Boolean, DateTime, Text, Float, Integer, JSON, ForeignKey, Enum as SQLEnum, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime

from app.shared.enums import UserRole

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone_number = Column(String(20), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(SQLEnum(UserRole), nullable=False, index=True)
    is_verified = Column(Boolean, default=False, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False, index=True)
    last_login_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    farmer_profile = relationship("FarmerProfile", back_populates="user", uselist=False)
    specialist_profile = relationship("SpecialistProfile", back_populates="user", uselist=False)
    bookings_as_farmer = relationship("Booking", foreign_keys="Booking.farmer_id", back_populates="farmer")
    bookings_as_specialist = relationship("Booking", foreign_keys="Booking.specialist_id", back_populates="specialist")
    payments = relationship("Payment", back_populates="payer")
    reviews_given = relationship("Review", foreign_keys="Review.reviewer_id", back_populates="reviewer")
    reviews_received = relationship("Review", foreign_keys="Review.reviewee_id", back_populates="reviewee")
    trust_score = relationship("TrustScore", back_populates="user", uselist=False)
    notifications = relationship("Notification", back_populates="user")
    support_tickets = relationship("SupportTicket", back_populates="user")

    __table_args__ = (
        Index('idx_user_email_active', 'email', 'is_active'),
        Index('idx_user_role_active', 'role', 'is_active'),
        Index('idx_user_created', 'created_at'),
    )
