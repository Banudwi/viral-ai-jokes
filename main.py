"""Viral AI One-Line Jokes — make.fun entry.

A program in the program/v1 harness pattern: it writes one original
one-line joke of at most 280 characters as plain text to /output/entry.txt.
One idea, one escalation: the assistant is so polite it apologizes to the
printer, thanks the Wi-Fi, and asks the toaster for consent — the politeness
climbs one object at a time until it needs permission to brown bread.
137 bytes. The output is fixed text: no randomness, no network, no input
files, so two runs produce the same file.
"""

# Champion-standard check (2026-12-07, measured by running main.py):
# artifact = 137 bytes, 1 line, inside the winners' 67-252 B range and
# the rank-1 band 106-198 B. One idea (the over-polite assistant), one
# escalation device (printer -> Wi-Fi -> toaster consent).

import os

ENTRY = "My AI assistant is so polite it apologized to the printer, thanked the Wi-Fi, and asked the toaster for consent before browning my bread."

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local run without a writable /output: mirror it next to the program.
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
