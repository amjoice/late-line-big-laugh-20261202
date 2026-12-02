"""Late Line, Big Laugh entry (program/v1).

Writes one short line of text to /output/entry.txt: the funniest excuse
for being late to work. The line was picked by drafting several
candidates and sparring them against the published judge criteria
(on-subject late excuse, sharper twist, freshness, tightness, and a
straight-faced believable excuse): a calendar timezone glitch that made
the speaker punctual yesterday and late today.
"""

import os

ENTRY = (
    "My calendar put this meeting in the wrong timezone, "
    "so I was punctual yesterday and late today."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
