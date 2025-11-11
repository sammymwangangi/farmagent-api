from sqlalchemy import Column, String, ForeignKey, Float, Text, Enum as SQLEnum, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
import enum

class LocationType(str, enum.Enum):
    FARM = "farm"
    HOME = "home"
    INSTITUTION = "institution"
    OTHER = "other"

class ServiceLocation(Base):
    __tablename__ = "service_locations"

    id = Column(String, primary_key=True)
    booking_id = Column(String, ForeignKey("bookings.id", ondelete="CASCADE"), unique=True, nullable=False)
    location_type = Column(SQLEnum(LocationType), nullable=False)
    address = Column(Text, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    access_notes = Column(Text, nullable=True)
    contact_person = Column(String(255), nullable=True)
    contact_phone = Column(String(20), nullable=True)

    # Relationships
    booking = relationship("Booking", back_populates="service_location")

    __table_args__ = (
        Index('idx_service_location_booking', 'booking_id'),
    )
