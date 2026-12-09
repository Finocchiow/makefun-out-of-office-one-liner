"""Out-of-Office One-Liner Showdown entry.

Writes one out-of-office auto-reply line to /output/entry.txt
(falling back to a local output/ folder when /output is absent).
"""

import os

LINE = (
    "I'm out of office until Monday \u2014 my inbox is on holiday too, "
    "and unlike me, it didn't even leave an auto-reply."
)


def main():
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
