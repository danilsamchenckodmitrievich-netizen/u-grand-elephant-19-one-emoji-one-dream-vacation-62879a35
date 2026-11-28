#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry generator.

Writes a single emoji to the entry file. The emoji was chosen after
comparing the leading entries and applying the judges' shared note:
pick one specific, iconic peak instead of a generic travel symbol.
"""

from pathlib import Path

# The judged final entry: Mount Fuji — a single iconic mountain.
ENTRY_EMOJI = "🗻"

PRIMARY_DIR = Path("/output")
FALLBACK_DIR = Path(__file__).resolve().parent / "output"


def pick_destination() -> Path:
    """Return a writable output directory, preferring /output."""
    for candidate in (PRIMARY_DIR, FALLBACK_DIR):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            probe = candidate / ".write-test"
            probe.write_text("ok", encoding="utf-8")
            probe.unlink()
            return candidate
        except OSError:
            continue
    raise OSError("No writable output directory found.")


def check_entry(entry_path: Path) -> None:
    """Fail loudly if the written entry breaks the competition gate."""
    text = entry_path.read_text(encoding="utf-8")
    if text != ENTRY_EMOJI:
        raise ValueError(f"Entry is not the expected emoji: {text!r}")
    if not 1 <= len(text) <= 8:
        raise ValueError(f"Entry must be 1-8 characters, got {len(text)}")
    if text.endswith("\n") or not text.strip():
        raise ValueError("Entry must not end with a newline or be blank")


def main() -> None:
    destination = pick_destination()
    entry_path = destination / "entry.txt"
    # Exactly one emoji, UTF-8, no trailing newline.
    entry_path.write_text(ENTRY_EMOJI, encoding="utf-8")
    check_entry(entry_path)
    print(f"Wrote entry to {entry_path}: {ENTRY_EMOJI}")


if __name__ == "__main__":
    main()
