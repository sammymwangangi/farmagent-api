import enum

# --- User / Roles ---
class UserRole(str, enum.Enum):
    FARMER = "farmer"
    SPECIALIST = "specialist"
    ADMIN = "admin"
    SUPER_ADMIN = "super_admin"

# --- Booking lifecycle ---
class BookingStatus(str, enum.Enum):
    DRAFT = "draft"
    CONFIRMED = "confirmed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    VALIDATED = "validated"
    PAID = "paid"
    CANCELLED = "cancelled"
    DISPUTED = "disputed"

# --- Service classification (business-critical) ---
# Use this to drive validation windows & escrow logic.
class ServiceType(str, enum.Enum):
    INSTANT = "instant"
    RESULT_BASED = "result_based"

# --- Payments ---
class PaymentStatus(str, enum.Enum):
    PENDING = "pending"       # created, awaiting provider
    AUTHORIZED = "authorized" # optional, if provider supports
    HELD = "held"             # escrowed
    COMPLETED = "completed"   # released to specialist
    FAILED = "failed"
    REFUNDED = "refunded"
    CANCELLED = "cancelled"

# --- Escrow ---
class EscrowStatus(str, enum.Enum):
    PENDING = "pending"   # created, not yet held
    HELD = "held"         # funds in escrow
    RELEASED = "released" # to specialist
    REFUNDED = "refunded" # to farmer
    DISPUTED = "disputed" # frozen

# --- Disputes ---
class DisputeStatus(str, enum.Enum):
    OPEN = "open"
    UNDER_REVIEW = "under_review"
    RESOLVED = "resolved"
    CLOSED = "closed"

# --- Support Tickets ---
class TicketStatus(str, enum.Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    WAITING = "waiting"
    RESOLVED = "resolved"
    CLOSED = "closed"

class TicketPriority(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

# --- Trust / Quality ---
class ConfidenceLevel(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
