"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes one deadpan excuse (<=160 characters) to /output/entry.txt.
Pure standard library; no network, no extra packages.
"""

import os

# Final line: deadpan fairness logic, a concrete 6 a.m. scene,
# and the family-chaos payoff in one breath.
MAX_CHARS = 160
EXCUSE = (
    "Fairness protocol, 6 a.m.: three children, one last mince pie, "
    "no adults awake. I ate it myself, so Christmas morning starts "
    "with everyone equally furious."
)


def checked(line: str) -> str:
    """Return the line only if it fits the one-line gate."""
    line = " ".join(line.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} chars, got {len(line)}")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(checked(EXCUSE) + "\n")


if __name__ == "__main__":
    main()
