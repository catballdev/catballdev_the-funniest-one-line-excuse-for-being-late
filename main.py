"""Deterministic make.fun entry writer for The Funniest One-Line Excuse for Being Late.

Reads ``line.txt`` relative to this script's directory and writes it unchanged
to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with
world-readable (0644) permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt next to this script into the configured output directory."""
    # Resolve relative to this file so execution works from any working directory.
    source_path = Path(__file__).resolve().parent / "line.txt"

    # Create the destination directory on demand if it does not exist yet.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw UTF-8 bytes verbatim so the trailing newline is preserved as-is.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())

    # Enforce 0644 permissions so the judge can always read entry.txt.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
