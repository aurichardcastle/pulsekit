"""Retry delay and rate limit helpers."""
import random
from typing import Mapping, Optional, Tuple


def backoff(attempt: int, base: float = 1.0, maximum: float = 60.0,
            jitter: float = 0.0, rng: Optional[random.Random] = None) -> float:
    """Return capped exponential delay with optional symmetric jitter."""
    if attempt < 0 or base < 0 or maximum < 0 or not 0 <= jitter <= 1:
        raise ValueError("invalid backoff parameters")
    delay = min(maximum, base * (2 ** attempt))
    source = rng or random
    return max(0.0, delay * (1 + source.uniform(-jitter, jitter)))


def parse_rate_limit(headers: Mapping[str, str]) -> Tuple[Optional[int], Optional[int]]:
    """Read x-rate-limit-remaining and x-rate-limit-reset headers."""
    lowered = {str(key).lower(): value for key, value in headers.items()}
    def integer(name: str) -> Optional[int]:
        value = lowered.get(name)
        if value is None:
            return None
        try:
            return int(value)
        except (TypeError, ValueError):
            return None
    return integer("x-rate-limit-remaining"), integer("x-rate-limit-reset")


def full_jitter(attempt: int, base: float = 1.0, maximum: float = 60.0, rng=None) -> float:
    """Return a uniformly randomized delay from zero to the capped backoff."""
    if attempt < 0 or base < 0 or maximum < 0:
        raise ValueError("attempt, base, and maximum must be non-negative")
    generator = rng if rng is not None else random
    cap = min(maximum, base * (2 ** attempt))
    return generator.uniform(0.0, cap)
