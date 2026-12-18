"""Write the competition one-line status update from line.txt to entry.txt.

Reads the entry next to this script and emits a world-readable copy into
the configured output directory without altering bytes or line endings.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory from MAKEFUN_OUTPUT_DIR or /output."""
    env_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(env_output_dir if env_output_dir else "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt with 0644 permissions."""
    # Anchor to __file__ because the runner may invoke main.py from another cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Transfer raw bytes verbatim so UTF-8 encoding and trailing newline stay intact; force 0644 regardless of umask.
    output_path.write_bytes(source_path.read_bytes())
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
