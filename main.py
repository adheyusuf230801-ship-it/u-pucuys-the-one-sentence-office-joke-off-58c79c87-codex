"""Write the deterministic office joke to the entry output directory."""

import os
from pathlib import Path


JOKE = "When the new hire needed a chair, my boss opened the performance reviews."


def main() -> None:
    if not 1 <= len(JOKE) <= 199:
        raise ValueError("Joke must contain 1 to 199 characters")
    if not JOKE.isprintable() or JOKE != JOKE.strip():
        raise ValueError("Joke must be a single line without surrounding whitespace")
    if not JOKE.endswith(".") or sum(JOKE.count(mark) for mark in ".!?") != 1:
        raise ValueError("Joke must contain exactly one sentence")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
