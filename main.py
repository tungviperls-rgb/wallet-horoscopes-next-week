"""make.fun entry: Wallet Horoscopes for Next Week.

Prints one horoscope line (at most 20 words) forecasting the week ahead
for a crypto wallet, and writes the same line to entry.txt in the output
directory so the judge can grade the file as well as stdout.
"""

import os
from pathlib import Path

LINE = "The moon is in your seed phrase: you'll check prices at 3am, sell the bottom, and call it strategy."

assert len(LINE.split()) <= 20, "horoscope must be at most 20 words"
# The 20-word cap is the bounty contract: the judge rejects longer lines,
# so the entry must fail loudly here rather than print an invalid line.


def main() -> None:
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
