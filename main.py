#!/usr/bin/env python3
"""Greg's Lid Just Popped — make.fun entry for
"The Funniest Thing Your Fridge Would Say".

Writes one short line of fridge dialogue to /output/entry.txt. The
voice could only belong to a fridge: it counts every door-opening,
keeps March's yoghurt cold, and has lived with him long enough to
name him Greg. The turn lands on the first read — Greg's lid just
popped — and the whole line fits in one breath.

Deterministic, stdlib only, no network. The output directory is taken
from $OUTPUT_DIR, then $MAKEFUN_OUTPUT_DIR (the grader's variable),
else /output.
"""

import os

ENTRY = (
    "I've kept March's yoghurt cold through 1,214 door-openings. "
    "We call him Greg. Greg's lid just popped."
)


def main() -> None:
    # Gate guard: 1-140 UTF-8 characters, not only whitespace, one line.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: temp file in the same directory, then rename, so a
    # partial write can never leave a truncated entry.txt behind.
    tmp_path = os.path.join(out_dir, "entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, path)
    # Read-back verification: the file on disk must be byte-identical to
    # the gated entry string (single line, no trailing newline).
    with open(path, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt read-back mismatch"
    assert not written.endswith(b"\n"), "entry.txt must have no trailing newline"


if __name__ == "__main__":
    main()
