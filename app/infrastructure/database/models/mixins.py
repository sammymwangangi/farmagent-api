from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, String, Boolean, func
from datetime import datetime
# Import the ONE TRUE Base
from app.infrastructure.database.session import Base

class UUIDMixin:
    id: Mapped[str] = mapped_column(String, primary_key=True)

class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

class SoftDeleteMixin:
    is_deleted: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
