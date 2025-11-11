from sqlalchemy import Column, String, Float, ForeignKey, Boolean, DateTime, Text, Index
from sqlalchemy.orm import relationship
from geoalchemy2 import Geography
from app.infrastructure.database.session import Base
from datetime import datetime

class FarmerProfile(Base):
    __tablename__ = "farmer_profiles"

    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    farm_name = Column(String(255), nullable=True)
    farm_size = Column(Float, nullable=True)  # acres
    farm_location = Column(Geography(geometry_type='POINT', srid=4326), nullable=True)
    crops_grown = Column(Text, nullable=True)  # JSON string or CSV
    preferred_language = Column(String(10), default="en", nullable=False)
    kyc_verified = Column(Boolean, default=False, nullable=False)
    kyc_document_url = Column(String(512), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="farmer_profile")

    __table_args__ = (
        Index('idx_farmer_location', 'farm_location', postgresql_using='gist'),
        Index('idx_farmer_user_id', 'user_id'),
        Index('idx_farmer_created', 'created_at'),
    )
