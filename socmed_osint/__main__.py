"""Allow running as: python -m socmed_osint"""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
