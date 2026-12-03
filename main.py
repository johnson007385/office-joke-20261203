"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line office joke to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no model calls.
Python standard library only.
"""

from pathlib import Path

JOKE = "The office has a wellness room; it's where we go to cry in ergonomic chairs."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character (1-200),
    # so the file holds exactly the joke and nothing else.
    output.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
