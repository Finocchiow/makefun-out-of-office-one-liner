"""Out-of-Office One-Liner Showdown.

Writes a single out-of-office auto-reply line to /output/entry.txt:
the inbox is on holiday too, and it did not even leave an auto-reply.
"""
import os

LINE = (
    "I'm out of office until Monday \u2014 my inbox is on holiday too, "
    "and unlike me, it didn't even leave an auto-reply."
)

def main() -> None:
    assert 1 <= len(LINE) <= 199
    assert LINE.count("\n") == 0
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
