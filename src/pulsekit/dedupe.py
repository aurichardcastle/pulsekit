"""Stable de-duplication helpers for CSV and JSON Lines."""
import csv
import json
from typing import Any, Dict, Iterable, List, Mapping


def dedupe_rows(rows: Iterable[Mapping[str, Any]], key: str) -> List[Dict[str, Any]]:
    """Keep the first row for each key value, preserving order."""
    seen = set()
    result = []
    for row in rows:
        value = row.get(key)
        if value not in seen:
            seen.add(value)
            result.append(dict(row))
    return result


def dedupe_csv(text: str, key: str) -> str:
    """De-duplicate CSV text by column and return CSV with its header."""
    reader = csv.DictReader(text.splitlines())
    if reader.fieldnames is None or key not in reader.fieldnames:
        raise ValueError("key must name a CSV column")
    rows = dedupe_rows(reader, key)
    from io import StringIO
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=reader.fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def dedupe_jsonl(text: str, key: str) -> str:
    """De-duplicate JSON Lines objects by key, preserving first occurrence."""
    rows = []
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as error:
            raise ValueError("invalid JSON on line %d" % number) from error
        if not isinstance(item, dict):
            raise ValueError("line %d must contain a JSON object" % number)
        rows.append(item)
    return "".join(json.dumps(row, separators=(",", ":"), ensure_ascii=False) + "\n"
                   for row in dedupe_rows(rows, key))
