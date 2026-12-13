"""Command line interface for pulsekit."""
import argparse
import json
import sys
from . import __version__
from . import dedupe as dedupe_module
from . import snowflake
from . import stats


def build_parser() -> argparse.ArgumentParser:
    """Build the pulsekit argument parser."""
    parser = argparse.ArgumentParser(prog="pulsekit", description="Small social data utilities")
    parser.add_argument("--version", action="version", version="pulsekit " + __version__)
    commands = parser.add_subparsers(dest="command", required=True)
    sf = commands.add_parser("snowflake", help="decode an X snowflake ID")
    sf.add_argument("id", type=int)
    dd = commands.add_parser("dedupe", help="deduplicate CSV or JSONL input")
    dd.add_argument("format", choices=("csv", "jsonl"))
    dd.add_argument("key")
    st = commands.add_parser("stats", help="calculate summary statistics")
    st.add_argument("values", nargs="+", type=float)
    return parser


def main(argv=None) -> int:
    """Run the command line and return a process status."""
    args = build_parser().parse_args(argv)
    try:
        if args.command == "snowflake":
            print(snowflake.decode_snowflake(args.id).isoformat())
        elif args.command == "dedupe":
            text = sys.stdin.read()
            print((dedupe_module.dedupe_csv(text, args.key) if args.format == "csv"
                   else dedupe_module.dedupe_jsonl(text, args.key)), end="")
        elif args.command == "stats":
            print(json.dumps({"count": len(args.values), "mean": stats.mean(args.values),
                              "median": stats.median(args.values), "stdev": stats.stdev(args.values)}))
        return 0
    except (ValueError, OSError) as error:
        print("pulsekit: " + str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
