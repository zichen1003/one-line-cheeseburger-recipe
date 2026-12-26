"""Write a one-line cheeseburger recipe to /output/entry.txt.

The recipe is assembled from ordered steps so the cooking sequence
stays obvious: toast the bun, sear and season the patty while the
cheese melts, add the classic condiments, then wrap briefly so the
whole sandwich steams together. Amounts are kept concrete (45g
patty, 60 seconds a side, a teaspoon each of ketchup and mustard,
two pickles) because a recipe you cannot actually follow is just
a list of ingredients.
"""

import os
import stat
from pathlib import Path

MAX_CHARS = 160

STEPS = [
    "Toast bun",
    "sear 45g beef patty 60s/side, salt+pepper, melt American cheese",
    # Rehydrated diced onion is the authentic fast-food detail:
    # sharp and crunchy without the raw-onion bite.
    "add 1tsp each ketchup/mustard, rehydrated onion, 2 pickles",
    # The wrap is the finishing step: trapped heat steams the bun
    # soft and marries the cheese, sauce, and pickles together.
    "wrap 60s to steam",
]

RECIPE = "; ".join(STEPS) + "."


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"recipe must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must be exactly one line")
    if line != line.strip() or "  " in line:
        raise ValueError("recipe must not contain stray whitespace")
    return line


def candidate_paths() -> list[Path]:
    """Grader output first, then a local fallback for manual runs."""
    paths = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        paths.append(Path(configured) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path.cwd() / "output" / "entry.txt")
    # De-duplicate while preserving priority order.
    seen: set[Path] = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def emit() -> Path:
    line = validate(RECIPE)
    last_error: OSError | None = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
        except OSError as error:
            last_error = error
            continue
        # The grader reads /output as a different user; keep it readable.
        target.chmod(
            stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
        )
        return target
    raise OSError("could not write entry.txt") from last_error


if __name__ == "__main__":
    emit()
