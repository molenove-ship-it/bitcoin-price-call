"""Bitcoin Price Call: One Number, One Case.

Writes a single forecast text -- a specific BTC/USD price for
21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning behind
that number -- to /output/entry.txt and prints it exactly.

The entry is a fixed, deterministic string: no input, no network,
no randomness. A built-in gate check refuses to write an entry
that would fail the competition gate (UTF-8 text, 1-280 chars,
not only whitespace, naming one specific price for the stated
hour).
"""

import os

ENTRY_PRICE = "$46,800"
TARGET_HOUR = "21:00 WIB"
TARGET_DATE = "5 Dec"

ENTRY = (
    "Bitcoin: $46,800 at 21:00 WIB, 5 Dec. The NSA quantum panic "
    "drove BTC to a $42,000 wick, but buyers reclaimed $45,500 and "
    "it holds $44-45k. Devs pledged quantum fixes by January, so "
    "the panic fades and price grinds to $46,800; Thursday's $715M "
    "ETF outflow caps a run to $50k."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the competition gate: 1-280 UTF-8 chars, not blank."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry is %d characters, gate requires 1-280" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    if ENTRY_PRICE not in text:
        raise ValueError("entry must name one specific BTC/USD price")
    if TARGET_HOUR not in text:
        raise ValueError("entry must name the stated hour (21:00 WIB)")
    if TARGET_DATE not in text:
        raise ValueError("entry must name the target date (5 Dec)")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
