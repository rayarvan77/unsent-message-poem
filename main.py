"""Write one poem about the last message you never sent.

The program writes the poem verbatim to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Python 3.13 standard library only. No network, no extra files.
"""

import os
import sys

POEM = """Drafts

At 2 a.m. the screen was the only light in the room,
and I typed your name like a door I was afraid to open.

I miss you — three words, then backspace, backspace,
until the sentence was a white field again.

I wrote I'm sorry in seven different ways.
None of them knew how to carry what I meant.
One said too much. One said nothing at all.
The truest one I deleted before I could read it twice.

Somewhere my phone still keeps it:
a draft with no address, no send button pressed,
a small grey ghost that wakes whenever your name
lights up a screen that isn't mine.

I tell myself you wouldn't have answered.
I tell myself the silence is a kind of answer.
But some nights the cursor blinks like a heartbeat,
and the unsent words are the loudest thing in the house.

If you ever wonder whether I thought of you —
I did. At 2 a.m. I always do.
The message is still there, unsent, unfinished,
waiting for the courage I never quite learned to send.
"""


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate_poem(text: str) -> list[str]:
    """Return a list of gate problems; empty means the poem passes."""
    problems: list[str] = []
    if not text.strip():
        problems.append("poem is empty or only whitespace")
    if len(text) > 1000:
        problems.append(f"poem is {len(text)} chars, gate allows at most 1000")
    if len(text) < 1:
        problems.append("poem is shorter than 1 char")
    return problems


def main() -> int:
    text = POEM
    problems = validate_poem(text)
    if problems:
        for p in problems:
            print(f"error: {p}", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Re-read what we wrote and confirm it is byte-for-byte the poem.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: written file differs from the poem", file=sys.stderr)
        return 1
    print(text, end="")
    print(f"\n[wrote {len(text)} chars to {path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
