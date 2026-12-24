"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output).
Pure standard library; the length guard keeps the line within the bounty limit.
"""
import os
from pathlib import Path


class Tagline:
    """Three verbs, one promise."""

    LIMIT = 140

    def __init__(self):
        self.actions = [
            "build the entry",
            "bundle the proof",
            "collect the bounty while you sleep",
        ]

    def render(self):
        listed = ", ".join(self.actions[:-1]) + f", and {self.actions[-1]}"
        line = f"I {listed}."
        assert len(line) <= self.LIMIT, len(line)
        return line


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(Tagline().render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
