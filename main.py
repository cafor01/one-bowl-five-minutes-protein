"""Entry for make.fun "One Bowl, Five Minutes: Best High-Protein Snack".

The contract is one plain-text recipe line of 1 to 180 characters, with no
title and no surrounding quotes. This module writes the chosen line as UTF-8
to /output/entry.txt with no trailing newline, creating /output if needed. It
is stdlib-only and deterministic: every run produces the same bytes.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Stir 1 cup shredded rotisserie chicken, 1/2 cup cottage cheese, 2 tbsp buffalo sauce; "
    "microwave 90 sec, crown with cold crisp celery and crumbled blue cheese—52g protein, 3 min."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 180


def check_contract(text: str) -> None:
    """Fail loudly before writing if the text breaks the published gate."""
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if text != text.strip():
        raise ValueError("entry text must not have leading or trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry text must be 1..{MAX_CHARS} characters, got {len(text)}")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry text exceeds 180 UTF-8 bytes")


def main(output_path: Path = DEFAULT_OUTPUT) -> None:
    """Validate ENTRY_TEXT, then write it as UTF-8 with no trailing newline."""
    check_contract(ENTRY_TEXT)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
