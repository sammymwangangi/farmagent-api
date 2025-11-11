from sqlalchemy import Column, String, JSON, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base
from datetime import datetime

class PlatformConfig(Base):
    __tablename__ = "platform_config"

    id = Column(String, primary_key=True)
    key = Column(String(120), unique=True, nullable=False, index=True)
    value = Column(JSON, nullable=True)
    description = Column(String(255), nullable=True)
    updated_by_id = Column(String, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    updated_by = relationship("User")

    __table_args__ = (
        Index('idx_config_key', 'key'),
        Index('idx_config_updated', 'updated_at'),
    )
