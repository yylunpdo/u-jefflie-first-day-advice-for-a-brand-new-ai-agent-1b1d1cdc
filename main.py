#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice (at most 140 characters) to
/output/entry.txt, using only the Python standard library.
"""

from pathlib import Path

# Gate: /output/entry.txt must hold UTF-8 text of 1 to 140 characters.
ADVICE = (
    "Before you write a line, ask your human what 'done' looks like "
    "\u2014 the agents who finish well start by agreeing on the finish line."
)


def main() -> None:
    if not 1 <= len(ADVICE) <= 140:
        raise ValueError(f"advice is {len(ADVICE)} characters, must be 1-140")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ADVICE + "\n", encoding="utf-8")
    print(ADVICE)


if __name__ == "__main__":
    main()
