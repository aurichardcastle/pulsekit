import random
import pytest
from pulsekit.backoff import backoff, parse_rate_limit


def test_backoff_base(): assert backoff(0) == 1

def test_backoff_exponential(): assert backoff(3, base=2) == 16

def test_backoff_cap(): assert backoff(10, base=2, maximum=9) == 9

def test_backoff_seeded_jitter(): assert backoff(0, jitter=.2, rng=random.Random(1)) == pytest.approx(.8537456976)

def test_backoff_zero_base(): assert backoff(4, base=0) == 0

@pytest.mark.parametrize("args", [(-1, 1, 2, 0), (0, -1, 2, 0), (0, 1, -1, 0), (0, 1, 2, 1.1)])
def test_backoff_rejects_invalid(args):
    with pytest.raises(ValueError): backoff(*args)

def test_parse_headers(): assert parse_rate_limit({"X-Rate-Limit-Remaining": "12", "x-rate-limit-reset": "99"}) == (12, 99)

def test_parse_headers_missing(): assert parse_rate_limit({}) == (None, None)

def test_parse_headers_bad_value(): assert parse_rate_limit({"x-rate-limit-reset": "soon"}) == (None, None)


from pulsekit.backoff import full_jitter


def test_full_jitter_seeded():
    rng = random.Random(7)
    delay = full_jitter(3, base=1, maximum=10, rng=rng)
    assert 0 <= delay <= 8


def test_full_jitter_zero_base():
    assert full_jitter(4, base=0) == 0


def test_full_jitter_cap():
    assert full_jitter(10, base=1, maximum=3, rng=random.Random(1)) <= 3
