"""Emit the bus-stop excuse competition entry deterministically to entry.txt.

Reads the single-line entry from ``line.txt`` alongside this script and writes
an identical world-readable ``entry.txt`` into the configured output directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt next to this script and write it verbatim to entry.txt."""
    # Anchor to this file's directory so running from any cwd still finds line.txt.
    repo_dir = Path(__file__).resolve().parent
    source_path = repo_dir / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_bytes = source_path.read_bytes()
    entry_path.write_bytes(entry_bytes)
    # Ensure the generated artifact is world-readable for the evaluation runner.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
