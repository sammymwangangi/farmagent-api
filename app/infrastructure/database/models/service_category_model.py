from sqlalchemy import Column, String, Float, Integer, Boolean, DateTime, Enum as SQLEnum, Index
from app.infrastructure.database.session import Base
from app.shared.enums import ServiceType
from datetime import datetime

class ServiceCategory(Base):
    __tablename__ = "service_categories"

    id = Column(String, primary_key=True)
    name = Column(String(120), unique=True, nullable=False, index=True)  # slug, e.g., "pest_control"
    display_name = Column(String(160), nullable=True)                    # e.g., "Pest Control"
    description = Column(String(512), nullable=True)
    icon_url = Column(String(512), nullable=True)

    # Classification & pricing
    service_type = Column(SQLEnum(ServiceType), nullable=False, default=ServiceType.INSTANT)  # instant|result_based
    validation_window_hours = Column(Integer, default=48, nullable=False)  # 48 for instant, 168 for result-based
    base_price = Column(Float, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    __table_args__ = (
        Index('idx_service_category_active', 'is_active', 'created_at'),
        Index('idx_service_category_type', 'service_type'),
    )
