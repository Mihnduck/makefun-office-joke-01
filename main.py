"""One-Line Office Joke Laugh-Off — entry program.

Writes our original one-line office joke to /output/entry.txt.

The joke is original work written in the building session: a manager so
busy he schedules a meeting with himself, then cancels it for being
unproductive. No network, no dependencies, fully deterministic: the same
text is written on every run.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
only white space. The joke below is a single line of 103 characters.
"""

import os
import sys

JOKE = (
    "My manager is so busy he scheduled a meeting with himself "
    "\u2014 then cancelled it for being unproductive."
)

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(JOKE)

    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes, {len(JOKE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
