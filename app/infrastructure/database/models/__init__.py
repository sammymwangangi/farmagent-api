"""
FarmAgent ORM Models
--------------------
Centralized import hub for all SQLAlchemy models and mixins.
Import this module in Alembic env so autogenerate can detect all tables:

    from app.infrastructure.database.models import Base
"""

# --- Base + Mixins ---
# If you maintain Base and mixins in models/mixins.py:
from .mixins import UUIDMixin, TimestampMixin, SoftDeleteMixin, Base

# If your project instead keeps Base in session.py, use this instead:
# from app.infrastructure.database.session import Base
# from .mixins import UUIDMixin, TimestampMixin, SoftDeleteMixin

# --- Core User & Profiles ---
from .user_model import User
from .farmer_profile_model import FarmerProfile
from .specialist_profile_model import SpecialistProfile

# --- Booking & Services ---
from .booking_model import Booking
from .service_location_model import ServiceLocation
from .service_category_model import ServiceCategory

# --- Payments & Escrow ---
from .payment_model import Payment
from .escrow_transaction_model import EscrowTransaction

# --- Reviews & Trust ---
from .review_model import Review
from .trust_score_model import TrustScore

# --- Events & Auditing ---
from .outbox_event_model import OutboxEvent
from .webhook_event_model import WebhookEvent
from .audit_log_model import AuditLog

# --- Notifications ---
from .notification_model import Notification
from .notification_preference_model import NotificationPreference

# --- Disputes & Support ---
from .dispute_model import Dispute
from .support_ticket_model import SupportTicket

# --- AI & Matching ---
from .specialist_availability_model import SpecialistAvailability
from .search_preference_model import SearchPreference
from .ai_match_score_model import AIMatchScore

# --- Platform Config ---
from .platform_config_model import PlatformConfig

__all__ = [
    # Base & Mixins
    "Base",
    "UUIDMixin",
    "TimestampMixin",
    "SoftDeleteMixin",
    # Core
    "User",
    "FarmerProfile",
    "SpecialistProfile",
    # Booking & Services
    "Booking",
    "ServiceLocation",
    "ServiceCategory",
    # Payments & Escrow
    "Payment",
    "EscrowTransaction",
    # Reviews & Trust
    "Review",
    "TrustScore",
    # Events & Auditing
    "OutboxEvent",
    "WebhookEvent",
    "AuditLog",
    # Notifications
    "Notification",
    "NotificationPreference",
    # Disputes & Support
    "Dispute",
    "SupportTicket",
    # AI & Matching
    "SpecialistAvailability",
    "SearchPreference",
    "AIMatchScore",
    # Config
    "PlatformConfig",
]
