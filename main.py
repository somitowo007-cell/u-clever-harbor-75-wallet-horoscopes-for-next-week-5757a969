"""Wallet Horoscopes for Next Week — make.fun one-liner entry.

Emits the Gemini wallet forecast to /output/entry.txt as UTF-8.
Standard library only, fully deterministic: one blessing for the
seed phrase, one curse for the gas fees.
"""

import os
import sys

FORECAST = (
    "Gemini wallet: Mercury retrograde means your seed phrase stays "
    "hidden and your gas fees stay humiliating."
)

RESULT_DIR = "/output"
RESULT_NAME = "entry.txt"


def publish(text: str) -> str:
    """Store the forecast in the output folder and report its path."""
    os.makedirs(RESULT_DIR, exist_ok=True)
    target = os.path.join(RESULT_DIR, RESULT_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)
    return target


def main() -> int:
    if not FORECAST.strip():
        print("forecast missing", file=sys.stderr)
        return 1
    saved_at = publish(FORECAST)
    print(f"forecast of {len(FORECAST)} chars saved at {saved_at}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
