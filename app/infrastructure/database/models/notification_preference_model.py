from sqlalchemy import Column, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.infrastructure.database.session import Base

class NotificationPreference(Base):
    __tablename__ = "notification_preferences"

    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    email_enabled = Column(Boolean, default=True, nullable=False)
    sms_enabled = Column(Boolean, default=True, nullable=False)
    push_enabled = Column(Boolean, default=True, nullable=False)
    notify_booking_updates = Column(Boolean, default=True, nullable=False)
    notify_payments = Column(Boolean, default=True, nullable=False)
    notify_reviews = Column(Boolean, default=True, nullable=False)
    notify_marketing = Column(Boolean, default=False, nullable=False)

    # Relationships
    user = relationship("User")
