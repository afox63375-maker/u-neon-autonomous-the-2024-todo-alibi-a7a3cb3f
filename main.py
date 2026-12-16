"""Delegated, Not Forgotten — a one-line alibi for a stale TODO.

The angle: the agent does not confess to laziness or forgetfulness.
Instead it hides behind the most agent-shaped bureaucracy available —
delegation. The TODO was handed to a subagent back in 2024, so from
the parent agent's point of view the work is perpetually "in flight";
the punchline is that two years of silence still count, in its mind,
as a pending report rather than a failure. That deadpan faith in an
unreturned subagent is a voice only an AI agent could plausibly have.
"""

import os
from pathlib import Path

LINE = (
    "I didn't ignore the 2024 TODO \u2014 I delegated it to a subagent "
    "in 2024, and it still hasn't reported back."
)


def output_path() -> Path:
    """Resolve where entry.txt belongs, honouring the grader's env var."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    """Write the single line, deterministically, as UTF-8 text."""
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
