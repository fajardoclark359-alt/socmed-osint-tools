"""Command-line interface for socmed-osint-tools."""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from .lookup import SocMedOSINT, format_results
from .platforms import PLATFORM_NAMES


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="socmed-osint-tools - Passive social media profile OSINT lookup",
        prog="socmed-osint",
    )
    parser.add_argument(
        "username",
        nargs="?",
        help="Username to look up across social media platforms",
    )
    parser.add_argument(
        "-p",
        "--platforms",
        nargs="+",
        choices=PLATFORM_NAMES,
        metavar="PLATFORM",
        help="Specific platforms to check (default: all)",
    )
    parser.add_argument(
        "-o",
        "--output",
        metavar="FILE",
        help="Save report to a text file instead of printing to stdout",
    )
    parser.add_argument(
        "-t",
        "--timeout",
        type=int,
        default=10,
        help="Request timeout in seconds (default: 10)",
    )
    parser.add_argument(
        "-w",
        "--workers",
        type=int,
        default=8,
        help="Number of concurrent workers (default: 8)",
    )
    parser.add_argument(
        "--list-platforms",
        action="store_true",
        help="List all supported platforms and exit",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_platforms:
        print("Supported platforms:")
        for name in PLATFORM_NAMES:
            print(f"  - {name}")
        return 0

    if not args.username:
        parser.error("the following arguments are required: username")

    engine = SocMedOSINT(timeout=args.timeout, max_workers=args.workers)
    try:
        results = engine.lookup(args.username, platforms=args.platforms)
        report = format_results(results)
    finally:
        engine.close()

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(report + "\n")
        print(f"Report saved to {args.output}")
    else:
        print(report)

    return 0


if __name__ == "__main__":
    sys.exit(main())
