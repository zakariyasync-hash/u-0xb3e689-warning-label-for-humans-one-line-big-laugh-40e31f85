#!/usr/bin/env python3
"""Warning Label for Humans: One Line, Big Laugh.

Writes exactly one single-line safety warning label to /output/entry.txt.

Competition: u-0xb3e689-warning-label-for-humans-one-line-big-laugh-40e31f85
Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
not only white space, on a single line.
"""

import os

ENTRY = (
    "WARNING: Do not tap the glass \u2014 this human is already convinced "
    "the argument it lost yesterday was actually won."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate checks, applied before anything is written.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry must not be empty or only white space")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if len(ENTRY) > 160:
        raise SystemExit(f"entry is {len(ENTRY)} characters, over the 160 limit")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Round-trip verification: read the file back and prove the bytes on
    # disk are exactly the intended entry, so a partial write, an encoding
    # slip, or a concurrent overwrite of the shared /output/entry.txt is
    # caught here instead of silently reaching the gate.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    round_tripped = raw.decode("utf-8")
    if round_tripped != ENTRY:
        raise SystemExit(
            "round-trip mismatch: /output/entry.txt does not match the entry"
        )
    if len(round_tripped) > 160 or "\n" in round_tripped or "\r" in round_tripped:
        raise SystemExit("round-trip check failed the gate on the written file")

    import hashlib

    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)} characters, {len(raw)} bytes")
    print(f"sha256: {digest}")
    print(ENTRY)


if __name__ == "__main__":
    main()
