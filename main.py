"""Quantum One-Liner Sprint entry.

Writes exactly one funny line to /output/entry.txt: something a quantum
computer would say, built around one specific surprising mechanism
(entanglement between two ordinary kitchen appliances) and its
second-beat consequence.

Deterministic: the same line on every run, no randomness, no network,
no input files, standard library only.
"""

import os
import sys

LINE = (
    "I entangled my toaster with the office kettle at 8:47. "
    "When the toast burned, the kettle boiled itself dry in sympathy. "
    "Facilities now bills them as one appliance."
)

MAX_CHARS = 280


def main():
    text = LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print("error: entry line exceeds 280 characters", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)

    # Round-trip check: what the grader will read must be exactly the line.
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != text:
        print("error: written entry does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
