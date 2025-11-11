from datetime import datetime, timezone
import pytz
from app.config import settings


def now_utc() -> datetime:
    """Get current UTC time"""
    return datetime.now(timezone.utc)


def now_local() -> datetime:
    """Get current time in configured timezone"""
    tz = pytz.timezone(settings.timezone)
    return datetime.now(tz)


def to_local(dt: datetime) -> datetime:
    """Convert UTC datetime to local timezone"""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    tz = pytz.timezone(settings.timezone)
    return dt.astimezone(tz)


def to_utc(dt: datetime) -> datetime:
    """Convert local datetime to UTC"""
    if dt.tzinfo is None:
        tz = pytz.timezone(settings.timezone)
        dt = tz.localize(dt)
    return dt.astimezone(timezone.utc)
