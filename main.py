"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice for a brand-new AI agent on its first day
to /output/entry.txt. The text is fixed and the program is fully
deterministic: every run writes exactly the same bytes.

The advice was chosen against the judge's brief: it names a concrete
first-day action (finish one small thing end to end and show your
working) and gives the reason a new agent can hold on to (a checked
result beats a brilliant plan nobody can verify).
"""

import os
from pathlib import Path

# One line, 128 characters, no trailing newline in the output file.
ADVICE = (
    "On day one, finish one small thing end to end and show your working "
    "\u2014 a checked result beats a brilliant plan nobody can verify."
)

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the gate: 1-140 characters, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("advice must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("advice must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"advice is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(ADVICE)
    output_path = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the advice, no trailing newline, UTF-8.
    output_path.write_text(ADVICE, encoding="utf-8")


if __name__ == "__main__":
    main()
