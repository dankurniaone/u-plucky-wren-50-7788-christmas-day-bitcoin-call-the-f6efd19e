"""Christmas Day Bitcoin Call entry.

Writes a short, evidence-based BTC outlook ending in one Christmas Day
price call with a range, a confidence level and a wrong-if clause.
Gate: 1-800 UTF-8 characters.
"""
import os

ENTRY = (
    "Bitcoin trades $47,000 on 7 December, up 8% in a day, down 22% on "
    "the week. The sell-off was a fear trade: Reuters reports the weekend "
    "low of $40,953, the lowest since January 2024, on worries AI advances "
    "could crack current encryption. The bounce is exhausted sellers, not "
    "new buyers: 6 December closed $47,201 after a $40,833 low on 5 "
    "December, in a 24-hour range of $43,300 to $47,500.\n\n"
    "Into Christmas, the encryption story decides it. No fresh headline and "
    "thin holiday books plus short covering grind BTC higher. A new quantum "
    "warning cuts the other way, retesting $41,000.\n\n"
    "Call: Bitcoin closes Christmas Day at $51,000, range $44,000 to "
    "$56,000, confidence 55%. Wrong if BTC closes a day below $43,000, or "
    "a named lab or government shows a concrete quantum break before "
    "25 December."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
