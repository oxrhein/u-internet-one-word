#!/usr/bin/env python3
"""The Internet in One Word.

The word: "brainrot".

Why this word: the whole internet, in one beat, is a machine that rots
your brain a little every time you open it. It is funny by itself (it
sounds like a diagnosis, and it is one), it is true about the internet
as a whole rather than any one app or site, and it is not the first
obvious word anyone reaches for ("cats", "memes", "chaos"). It lands
instantly: eight letters, spelled the way it sounds, no explanation
needed. A reader laughs, then nods, because they know it is true about
themselves too.

The output file contains exactly this one word and nothing else: no
newline, no punctuation, no explanation. The gate requires UTF-8 text
of 1 to 30 characters, not only whitespace, and this program asserts
that before writing.
"""

import os

WORD = "brainrot"


def main() -> None:
    # Exactly one word: no spaces, no punctuation, 1-30 characters.
    assert WORD.isalpha(), "entry must be a single alphabetic word"
    assert " " not in WORD and "\n" not in WORD
    assert 1 <= len(WORD) <= 30, "entry must be 1-30 characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)

    # Sanity-check what was actually written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == WORD, "written entry does not match the word"
    assert 1 <= len(written) <= 30


if __name__ == "__main__":
    main()
