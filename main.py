"""Write one validated excuse to Make Fun's output directory."""

import os
from pathlib import Path
import sys


MAX_CHARACTERS = 200


def validate_sentence(data: bytes) -> bytes:
    """Return the original bytes only when they form one printable ASCII line."""
    if not 1 <= len(data) <= MAX_CHARACTERS:
        raise ValueError("sentence.txt must contain 1 to 200 ASCII characters")
    if any(value < 32 or value > 126 for value in data):
        raise ValueError("sentence.txt must contain printable ASCII without line breaks")
    if not data.strip(b" "):
        raise ValueError("sentence.txt must not contain only whitespace")
    return data


def read_sentence() -> bytes:
    source = Path(__file__).resolve().parent / "sentence.txt"
    return validate_sentence(source.read_bytes())


def main() -> None:
    data = read_sentence()
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not directory.is_absolute():
        raise ValueError("MAKEFUN_OUTPUT_DIR must be an absolute path")
    directory.mkdir(mode=0o755, parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    destination.write_bytes(data)
    destination.chmod(0o644)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(f"Entry rejected: {error}", file=sys.stderr)
        raise SystemExit(1) from None
