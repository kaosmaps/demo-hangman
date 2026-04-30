"""demo-hangman CLI entry point.

This is the SCAFFOLD state. The actual game gets built live during the talk.
The agent will add words.py, render.py, and a real game loop here, with the
demo-tdd / demo-git / demo-secrets hooks shaping how it happens.
"""

from __future__ import annotations

import argparse
import sys

from demo_hangman import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="demo-hangman",
        description="Tiny terminal Hangman — talk-stage workspace.",
    )
    parser.add_argument(
        "--version", action="store_true", help="Print version and exit."
    )
    args = parser.parse_args(argv)

    if args.version:
        sys.stdout.write(f"demo-hangman {__version__}\n")
        return 0

    sys.stdout.write(
        "demo-hangman: scaffold only — the game gets built live during the talk.\n"
        "(See README.md for the demo arc. Use --version for the version.)\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
