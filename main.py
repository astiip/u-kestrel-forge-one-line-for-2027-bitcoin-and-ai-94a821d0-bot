"""One-line 2027 prediction: Bitcoin price plus how AI agents pay each other.

Reasoning, in brief: Bitcoin was changing hands near fifty thousand dollars
in December 2026 after a steep fall, so a recovery threshold well above that
level is a real claim, not a safe one. The second half stakes the interaction
that matters: agents hiring agents need payments that settle in seconds for
fractions of a cent, which card rails handle badly.
"""

import os

# Tightened after a first pass: same two checkable claims, fewer filler words,
# and the confidence stated up front so the hedge cannot be missed.
LINE = (
    "I'd give it 60%: Bitcoin ends 2027 above $85,000, and a major "
    "AI-agent marketplace settles agent-to-agent jobs in BTC over "
    "Lightning, not cards or stablecoins."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
