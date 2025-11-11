import uuid
from ulid import ULID


def generate_uuid() -> str:
    """Generate UUID v4"""
    return str(uuid.uuid4())


def generate_ulid() -> str:
    """Generate ULID (sortable, time-based)"""
    return str(ULID())
