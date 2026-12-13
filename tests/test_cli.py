import json
from pulsekit.cli import build_parser, main


def test_parser_snowflake(): assert build_parser().parse_args(["snowflake", "0"]).id == 0

def test_parser_stats(): assert build_parser().parse_args(["stats", "1", "2"]).values == [1.0, 2.0]

def test_version(capsys):
    try: main(["--version"])
    except SystemExit as exc: assert exc.code == 0
    assert "pulsekit" in capsys.readouterr().out

def test_stats_cli(capsys):
    assert main(["stats", "1", "3"]) == 0
    assert json.loads(capsys.readouterr().out)["mean"] == 2

def test_snowflake_cli(capsys):
    assert main(["snowflake", "0"]) == 0
    assert "+00:00" in capsys.readouterr().out

def test_dedupe_cli(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin.read", lambda: "id\n1\n1\n")
    assert main(["dedupe", "csv", "id"]) == 0
    assert capsys.readouterr().out == "id\n1\n"

def test_error_status(capsys):
    assert main(["snowflake", "-1"]) == 2
    assert "non-negative" in capsys.readouterr().err
