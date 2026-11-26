"""Invent a Word We Need: one coined English word and its one-line definition."""

import os

ENTRY = "nameshold (n.): the point past which it is too late to ask someone's name, so you never will."


MAX_CHARS = 140


def main() -> None:
    # Mirror the bounty's gate: UTF-8 text of 1 to 140 characters, not only white space.
    if not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars; the gate allows 1 to {MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
