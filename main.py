"""Late excuse v5: the meter guard, tightened to the bone.

Deterministic: one fixed line, no randomness, clock, network, or input.
Evolution of v4 (winner elements kept): parking meter, 17 minutes,
arms crossed, curbside bailiff, expiry, no car. The only patch is
compression -- "that" and "anyway" are cut, so the absurd vigil lands
faster and the deadpan twist hits drier. 110 bytes, inside the
1-200 character gate, and tighter for the fewer-bytes tie-break.
"""

import os
from pathlib import Path

EXCUSE = (
    "I guarded a parking meter for 17 minutes, arms crossed "
    "like a curbside bailiff; it expired. I don't own a car."
)
LIMIT = 200  # one line, at most 200 characters (gate)


def cleaned(line):
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if len(line) > LIMIT or len(line.encode("utf-8")) > LIMIT:
        raise ValueError("excuse over limit")
    if "\n" in line or "\r" in line or line != line.strip() or "  " in line:
        raise ValueError("excuse must be one clean line")
    return line


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(cleaned(EXCUSE), encoding="utf-8")


if __name__ == "__main__":
    main()
