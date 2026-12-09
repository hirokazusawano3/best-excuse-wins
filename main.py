#!/usr/bin/env python3
"""Best Excuse Wins — the entry program.

The excuse lives in one-liner.txt: one line of at most 140 characters
for missing a deadline, built to be said out loud to a colleague with a
straight face. No traffic, no alarms, no dogs eating anything — a
misunderstanding between two professionals, one of whom is a date.

This program checks the excuse fits and says it the way it will be
said: once, calmly, like it explains everything.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 140  # the bounty's limit


def load_excuse(path: Path = LINE_FILE) -> str:
    """Return the single excuse, refusing a short story."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; an excuse is one breath")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: unlike the deadline, this limit is real")
    if "deadline" not in lines[0].lower():
        raise SystemExit("the deadline is never mentioned: an excuse must name what was missed")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text

def main() -> None:
    print(deliver(load_excuse()))


if __name__ == "__main__":
    main()
