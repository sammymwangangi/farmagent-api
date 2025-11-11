from enum import Enum


class UserRole(str, Enum):
    FARMER = "farmer"
    SPECIALIST = "specialist"
    ADMIN = "admin"
    SUPER_ADMIN = "super_admin"


class BookingStatus(str, Enum):
    DRAFT = "draft"
    CONFIRMED = "confirmed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    VALIDATED = "validated"
    PAID = "paid"
    CANCELLED = "cancelled"
    DISPUTED = "disputed"


class ServiceType(str, Enum):
    INSTANT = "instant"
    RESULT_BASED = "result_based"


class PaymentStatus(str, Enum):
    PENDING = "pending"
    HELD = "held"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"
