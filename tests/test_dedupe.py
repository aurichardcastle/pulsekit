import pytest
from pulsekit.dedupe import dedupe_rows, dedupe_csv, dedupe_jsonl


def test_rows_keep_first(): assert dedupe_rows([{"id": 1, "v": "a"}, {"id": 1, "v": "b"}], "id") == [{"id": 1, "v": "a"}]

def test_rows_preserve_order(): assert [r["id"] for r in dedupe_rows([{"id": 2}, {"id": 1}], "id")] == [2, 1]

def test_rows_missing_key_collapses(): assert len(dedupe_rows([{}, {}], "id")) == 1

def test_csv(): assert dedupe_csv("id,v\n1,a\n1,b\n2,c\n", "id") == "id,v\n1,a\n2,c\n"

def test_csv_bad_key():
    with pytest.raises(ValueError): dedupe_csv("id\n1\n", "other")

def test_csv_empty():
    with pytest.raises(ValueError): dedupe_csv("", "id")

def test_jsonl(): assert dedupe_jsonl('{"id":1}\n{"id":1,"x":2}\n', "id") == '{"id":1}\n'

def test_jsonl_ignores_blank_lines(): assert dedupe_jsonl('\n{"id":1}\n', "id") == '{"id":1}\n'

def test_jsonl_invalid_json():
    with pytest.raises(ValueError, match="line 1"): dedupe_jsonl("nope\n", "id")

def test_jsonl_non_object():
    with pytest.raises(ValueError, match="object"): dedupe_jsonl("[]\n", "id")

def test_jsonl_unicode(): assert "café" in dedupe_jsonl('{"id":1,"v":"café"}', "id")
