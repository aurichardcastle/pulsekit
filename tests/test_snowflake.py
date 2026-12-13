from datetime import datetime, timezone
import pytest
from pulsekit.snowflake import decode_snowflake, encode_timestamp, snowflake_datetime, EPOCH_MS


def test_epoch_id(): assert decode_snowflake(0) == datetime.fromtimestamp(EPOCH_MS / 1000, timezone.utc)

def test_decode_known_timestamp(): assert decode_snowflake(1 << 22).timestamp() == (EPOCH_MS + 1) / 1000

def test_negative_id():
    with pytest.raises(ValueError): decode_snowflake(-1)

def test_alias(): assert snowflake_datetime(123) == decode_snowflake(123)

def test_encode_epoch(): assert encode_timestamp(datetime.fromtimestamp(EPOCH_MS / 1000, timezone.utc)) == 0

def test_encode_round_trip_millisecond():
    dt = datetime.fromtimestamp((EPOCH_MS + 1234) / 1000, timezone.utc)
    assert decode_snowflake(encode_timestamp(dt)) == dt

def test_encode_naive_rejected():
    with pytest.raises(ValueError): encode_timestamp(datetime(2020, 1, 1))
