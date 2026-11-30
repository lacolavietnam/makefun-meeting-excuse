"""Entry program for the make.fun bounty "The Funniest Excuse for Skipping a Meeting".

Writes the entry text to /output/entry.txt, where the program/v1
harness gate checks it (1-140 characters) and the house judge reads it.
"""

import os

TEXT = "I can't make the meeting \u2014 my couch sent a calendar invite for the same slot and its attendance is mandatory."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Self-check: read the output back and fail loudly on any mismatch,
    # so a broken write can never silently pass the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written.encode("utf-8") != TEXT.encode("utf-8"):
        raise SystemExit("entry mismatch: /output/entry.txt does not match TEXT")
    if not 1 <= len(written) <= 140:
        raise SystemExit("entry out of gate: must be 1-140 characters")


if __name__ == "__main__":
    main()
