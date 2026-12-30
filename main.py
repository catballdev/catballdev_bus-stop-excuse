"""Write the competition entry from line.txt deterministically to entry.txt in MAKEFUN_OUTPUT_DIR or /output."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR if non-empty, otherwise fall back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt next to this script verbatim into entry.txt with 0644 permissions."""
    # Anchor line.txt to this module's directory so cwd does not matter.
    source_line_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw bytes to preserve UTF-8 and trailing newline, then force 0644 regardless of umask.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_line_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
