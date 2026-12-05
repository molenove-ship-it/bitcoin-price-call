"""Bitcoin Price Call: One Number, One Case.

Writes a single forecast text -- a specific BTC/USD price for
21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning behind
that number -- to /output/entry.txt and prints it exactly.

The entry is a fixed, deterministic string: no input, no network,
no randomness. A built-in gate check refuses to write an entry
that would fail the competition gate (UTF-8 text, 1-280 chars,
not only whitespace, naming one specific price for the stated
hour).

Forecast (revised 2026-12-05 ~10:00 UTC, live BTC ~$44,500):
the $42,000 wick was bought back, but the bounce stalls under
$46,000 and $46,329 resistance, so the call is a sideways drift
to $45,400 by the stated hour, not a run to $50,000.
"""

import os

ENTRY_PRICE = "$45,400"
TARGET_HOUR = "21:00 WIB"
TARGET_DATE = "5 Dec"

ENTRY = (
    "Bitcoin: $45,400 at 21:00 WIB, 5 Dec. The $42,000 wick was bought "
    "back, but the bounce stalls under $46,000 and $46,329 resistance; "
    "with the quantum panic fading yet Thursday's $715M ETF outflow "
    "still weighing, price drifts sideways to $45,400."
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
