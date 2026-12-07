#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — r2 fix.

Writes one tight BTC outlook to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1-800 characters.
"""
import os

ENTRY = (
    "Call: Bitcoin closes Christmas Day at $50,000, range $43,000 to $56,000, "
    "confidence 50%.\n"
    "\n"
    "Bitcoin trades $46,700 on 7 December, down 22% this week after the NSA's "
    "2 December warning drove it to $40,953, the lowest since Jan 2024. "
    "The panic overshot: the warning never named Bitcoin, which runs on "
    "secp256k1/SHA-256, and Anthropic and OpenAI said on 6 December: no "
    "immediate threat.\n"
    "\n"
    "The washout was real: $4.5 billion liquidated in a day, open interest down "
    "23% to $15.5 billion, realized losses near $9 billion in two days. "
    "Exhausted sellers, not new buyers: the bounce is short covering, so the grind into "
    "Christmas stays slow ahead of the Fed meeting on 9 December.\n"
    "\n"
    "Wrong if BTC closes a day below $43,000, or a named lab or government "
    "shows a concrete quantum break before Christmas."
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
