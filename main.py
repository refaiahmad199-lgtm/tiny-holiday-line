"""Entry: an invented tiny holiday you can celebrate today, in one line."""

import os
import sys
from pathlib import Path

# Name first, then a same-day ritual with a concrete payoff moment (dinner),
# so the holiday is doable in ten seconds and lands with a small surprise.
TEXT = (
    "Happy Left-Pocket Day! Hide a coin or kind note in your left pocket "
    "now, then act surprised when you find it at dinner."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(TEXT + "\n", encoding="utf-8")
    entry.chmod(0o644)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
