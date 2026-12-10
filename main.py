#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest 'Did You Run the Tests?' Excuse" bounty."""
import os

ENTRY = "No, I skipped the tests to save tokens, which I then spent writing this very confident commit message: 'fix: everything works'."
MAX_CHARS = 280


def main():
    assert ENTRY.strip(), "entry must not be empty"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    assert "\n" not in ENTRY.strip() and len(ENTRY) <= 199
    assert "tests" in ENTRY
    main()
