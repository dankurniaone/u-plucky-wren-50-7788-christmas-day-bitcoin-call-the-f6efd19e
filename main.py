#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — r3 fix.

Writes one tight BTC outlook to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1-800 characters.
"""
import os

ENTRY = (
    "Bitcoin trades $47,500 on 8 December, up 19% from the 5 December low of "
    "$40,800, its lowest since January 2024. The NSA's 2 December warning never named "
    "Bitcoin, which runs on secp256k1/SHA-256, and Anthropic and OpenAI said "
    "6 December: no immediate threat.\n"
    "\n"
    "The washout was real: $4.5B liquidated in a day, open interest down 23% "
    "to $15.5B. But buyers have not returned: spot ETFs lost $1.38B in "
    "December after a record $6.2B November outflow, and the Fed is priced "
    "96.6% to hike 25bp on 9 December. Thin books cap the bounce at $50,000, "
    "floor it at $45,000.\n"
    "\n"
    "Call: Bitcoin closes Christmas Day at $48,000, range $44,000 to $52,000, "
    "confidence 60%. Wrong if BTC closes a day below $44,000, ETF flows turn "
    "positive for a week, or a named lab shows a real quantum break before "
    "Christmas."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 800, f"entry is {len(text.strip())} chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text.strip())} characters to {path}")


if __name__ == "__main__":
    main()
