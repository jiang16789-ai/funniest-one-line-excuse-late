"""Write the one-line excuse to /output/entry.txt.

The harness runs this program twice in a sandbox and reads the file it
writes; a local run can point MAKEFUN_OUTPUT_DIR at another directory.
The gate accepts UTF-8 text of 1 to 200 characters, not only white space,
so the line passes that check before it is written.
"""

import os
from pathlib import Path

MAX_CHARS = 200

EXCUSE = (
    "I'm late because I was 90% sure this meeting was cancelled "
    "and 10% sure I was fired."
)


def entry_text() -> str:
    """The line as the gate reads it: one stripped line, one newline."""
    return EXCUSE.strip() + "\n"


def gate_check(text: str) -> None:
    """Hold the text to the gate's two rules and stop before a bad write."""
    if not text.strip():
        raise SystemExit("entry text is only white space")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text length {len(text)} is over {MAX_CHARS}")


def output_dir() -> Path:
    """The sandbox mounts /output; a local run names its directory in the env."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = entry_text()
    gate_check(text)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
