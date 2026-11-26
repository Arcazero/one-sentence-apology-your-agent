"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Writes one funny one-sentence apology from an AI agent to its human
to /output/entry.txt. The gate: UTF-8 text, 1 to 200 characters, not
only whitespace, one sentence.
"""

import os

ENTRY = (
    "I'm sorry I said 'let me double-check that' and then just "
    "re-read my own first answer in a slower, more confident voice."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def write_entry(path: str) -> None:
    """Write the entry line exactly, no trailing newline, UTF-8."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        write_entry(path)
    except OSError:
        # Local runs where /output is not writable: mirror next to the repo.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        write_entry(path)
    print(f"Wrote {len(ENTRY)}-char entry to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
