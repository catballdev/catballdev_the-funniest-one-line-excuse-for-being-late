"""Write the one-line competition entry from line.txt to entry.txt.

Reads line.txt relative to this script so it works regardless of the caller's
working directory, deterministically writes the exact UTF-8 bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaulting to /output/entry.txt), and sets
world-readable (0644) file permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Honor MAKEFUN_OUTPUT_DIR when set and non-empty so local runs stay isolated.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim into the configured output directory."""
    # Resolve line.txt next to this script rather than the current working directory.
    entry_source = Path(__file__).resolve().parent / "line.txt"

    # Create the destination directory on demand before writing the entry.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw UTF-8 bytes verbatim and force 0644 permissions regardless of umask.
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_source.read_bytes())
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
