#!/usr/bin/env python3
"""The Internet in One Word — entry program.

The whole internet, boiled down to a single word, is "brainrot": every
scroll rots your brain a little more, and the word itself sounds like
the diagnosis it describes. It is funny on its own, it says something
true about the internet as a whole (not one app, not one mood), and it
is not the first lazy answer anyone reaches for — "chaos", "memes" and
"cats" all got there first. Eight letters, spelled the way it sounds,
and it lands before the reader has time to think. They laugh, then
they nod, because they know it is true about themselves too.

The program writes exactly that one word to entry.txt in the output
folder and nothing else: no newline, no punctuation, no explanation.
The gate wants UTF-8 text of 1 to 30 characters that is not only
whitespace, and the checks below enforce that before anything is
written.
"""

import os
from pathlib import Path

# "brainrot" is the internet's own diagnosis: every feed, short video and
# doomscroll session rots attention a little more, and the word itself
# sounds like the condition it names — one word that accuses the reader
# and the internet at the same time.
ENTRY_WORD = "brainrot"


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_word(word: str) -> None:
    """One word only: alphabetic, no spaces, 1-30 characters."""
    assert word.isalpha(), "entry must be a single alphabetic word"
    assert " " not in word, "entry must not contain a space"
    # Exactly one token: splitting on any whitespace must leave one piece.
    assert len(word.split()) == 1, "entry must be exactly one token"
    assert 1 <= len(word) <= 30, "entry must be 1-30 characters"


def main() -> None:
    check_word(ENTRY_WORD)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_WORD, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the word.
    assert target.read_text(encoding="utf-8") == ENTRY_WORD
    assert 1 <= len(target.read_text(encoding="utf-8")) <= 30
    # Byte-exact: the file must hold the word and nothing else — no
    # trailing newline, no BOM, no padding.
    assert target.stat().st_size == len(ENTRY_WORD.encode("utf-8"))


if __name__ == "__main__":
    main()
