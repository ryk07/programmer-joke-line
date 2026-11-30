"""Funniest Programmer Joke — one-liner entry.

Writes a single original programmer joke (<=140 chars) to /output/entry.txt.
Stdlib only. The output path is the absolute path the rules name; no
relative paths, no process.cwd() anywhere.
"""

import os

JOKE = "I fixed the bug by deleting the feature. The ticket's been closed six months and nobody's noticed yet."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = JOKE.strip()
    if not line:
        raise SystemExit("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if len(line) > 140:
        raise SystemExit(f"entry line is {len(line)} chars, over the 140-char cap")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
