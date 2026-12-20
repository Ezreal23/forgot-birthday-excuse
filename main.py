#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a birthday."""

from pathlib import Path

LINE = (
    "I set three reminders, dismissed the last one while holding your "
    "unwrapped present, and my brain filed that under 'birthday handled.'"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
