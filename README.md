# pulsekit

A small, zero-dependency Python toolkit for common social data tasks. Python 3.9+.

## Install

```sh
python -m pip install .
```

## Examples

```python
from pulsekit.stats import engagement_rate, median

print(median([8, 2, 5]))  # 5
print(engagement_rate(20, 4, 6, 1000))  # 0.03
```

```sh
pulsekit stats 10 20 30
pulsekit snowflake 1499071466437597184
printf 'id,name\n1,Ada\n1,Grace\n' | pulsekit dedupe csv id
python -m pulsekit --help
```

The library also provides exponential retry delays, CSV/JSONL de-duplication, and UTC timestamp decoding for Twitter/X snowflake IDs. All functions use the Python standard library only.

## Development

Run `python -m pytest -q`. See [CONTRIBUTING.md](CONTRIBUTING.md) and [ROADMAP.json](ROADMAP.json).
