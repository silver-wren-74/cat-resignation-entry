"""The Cat's One-Line Resignation Letter — make.fun entry.

One line, at most 25 words, in which a house cat formally resigns
from living with its human: a deadpan memo left for the human,
played straight in resignation register.
"""

import os

# First draft: "Dear Human, I resign from living here because the
# food is late and the litter box is dirty, effective immediately."
# Revision pass against the judge criteria (funny > relatable >
# original, formal register played straight): the draft's vague
# "food is late / litter box is dirty" becomes the human acting in
# second person at an exact time ("you fed me at 6:07, left my
# litter unscooped") — the two real frictions every cat owner
# recognises, no stock naps/boxes joke. "I hereby resign" keeps
# the formal memo voice, and the static "effective immediately"
# ending is replaced by a consequence the human must act on:
# collecting the cat's collar and a hairball from their pillow
# tonight, the severance package as the final sting. Exactly
# 25 words, 136 characters.
LINE = (
    "Dear Human, I hereby resign: you fed me at 6:07, left my "
    "litter unscooped, so collect my collar and a hairball from "
    "your pillow tonight."
)


def main() -> None:
    words = LINE.split()
    assert len(words) <= 25, f"{len(words)} words exceeds the 25-word cap"
    assert 1 <= len(LINE) <= 200, f"{len(LINE)} chars outside 1-200 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
