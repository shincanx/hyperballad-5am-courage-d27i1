"""The song on repeat in my life longest, in one line.

I chose Björk's "Hyperballad" over safer, more obvious repeat songs
because the replay moment is so specific and strange: the early-morning
ritual of imagining car parts and cutlery thrown off a cliff before the
day properly starts. That image has become a private courage ritual —
absurd enough to make me laugh at 5am, sincere enough to get me out the
door. The entry keeps the title, the exact moment that triggers the
replay, the time of day, and the feeling it lends me, all inside a
single line under the 200-character limit. No long lyric is quoted; the
moment is described in my own words so the line stays personal rather
than becoming a lyric sheet. The script uses only the standard library
and writes exactly one line plus a trailing newline to entry.txt inside
the directory named by MAKEFUN_OUTPUT_DIR, falling back to the current
directory when that variable is unset.
"""

import os
from pathlib import Path

LINE = (
    '"Hyperballad" by Björk — since 2019 I have replayed her throwing '
    "car parts off a cliff at 5am, shoes half-tied before my shift, "
    "borrowing courage to feel brave and slightly unhinged."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
