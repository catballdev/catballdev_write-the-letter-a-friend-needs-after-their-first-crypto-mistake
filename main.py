"""Emit the competition entry letter into the configured output directory.

Reads ``line.txt`` from the same directory as this script and writes its exact
UTF-8 bytes to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to
``/output``) with world-readable (0644) permissions. Output is deterministic
regardless of the caller's working directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the destination directory from MAKEFUN_OUTPUT_DIR or /output."""
    # Treat an unset or empty env var as absent and fall back to /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the entry letter verbatim to the output directory."""
    # Resolve line.txt relative to this script so invocation cwd does not matter.
    source = Path(__file__).resolve().parent / "line.txt"

    # Ensure the target output directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw UTF-8 bytes verbatim and mark entry.txt world-readable (0644).
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
