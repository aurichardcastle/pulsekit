"""Twitter/X snowflake timestamp decoding."""
from datetime import datetime, timedelta, timezone

EPOCH_MS = 1288834974657


def decode_snowflake(identifier: int) -> datetime:
    """Decode a Twitter/X snowflake ID to an aware UTC datetime."""
    value = int(identifier)
    if value < 0:
        raise ValueError("snowflake ID must be non-negative")
    milliseconds = (value >> 22) + EPOCH_MS
    return datetime.fromtimestamp(milliseconds / 1000, tz=timezone.utc)


def encode_timestamp(timestamp: datetime) -> int:
    """Encode a UTC datetime into the timestamp portion of a snowflake."""
    if timestamp.tzinfo is None:
        raise ValueError("timestamp must be timezone-aware")
    milliseconds = int(timestamp.timestamp() * 1000)
    return max(0, milliseconds - EPOCH_MS) << 22


def snowflake_datetime(identifier: int) -> datetime:
    """Alias for decode_snowflake."""
    return decode_snowflake(identifier)
