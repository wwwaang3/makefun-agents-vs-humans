"""Deterministic entry generator for the Agents vs Humans 2027 bounty."""

import os
from pathlib import Path

MAX_CHARS = 180

THESIS = (
    "AI agents will ship better everyday apps than humans by the end of 2027 "
    "because an app generated for one person sheds every ad, menu, and "
    "compromise meant for strangers."
)


def build_entry() -> str:
    """Validate and return the single-sentence thesis for entry.txt."""
    text = THESIS.strip()
    if not text or not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Entry length {len(text)} out of bounds 1..{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newlines")
    return text


def output_path() -> Path:
    """Resolve the target entry file inside MAKEFUN_OUTPUT_DIR or /output."""
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    out_dir = Path(raw_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    """Write the validated thesis bytes deterministically to entry.txt."""
    entry = build_entry()
    output_path().write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
