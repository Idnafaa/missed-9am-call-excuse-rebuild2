"""Write the one-line excuse for the missed 9 AM call.

The joke is the quiet horror of remote work: punctual, muted,
camera off, nodding along in a meeting nobody else is in,
because the link belonged to last week.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I joined at 8:59, muted, camera off, nodding along "
    "— then realised it was last week's link and I was alone."
)


def output_dir() -> Path:
    """Pick the first output location the runner offers us."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    if not 1 <= len(EXCUSE) <= 120:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, gate is 120")
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
