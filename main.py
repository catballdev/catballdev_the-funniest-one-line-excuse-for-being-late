"""Write the one-line late excuse for make.fun deterministically.

Loads ``line.txt`` from this script's own directory and writes its exact bytes
to ``entry.txt`` under ``MAKEFUN_OUTPUT_DIR`` (or ``/output`` by default),
setting mode 0644 so the output is readable by everyone.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Resolve MAKEFUN_OUTPUT_DIR, falling back to /output when unset or empty."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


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
