"""Late Line, Big Laugh entry (program/v1).

Writes one short line of text to /output/entry.txt: the funniest excuse
for being late to work. The line was picked by drafting several
candidates and sparring them against the published judge criteria
(on-subject late excuse, sharper twist, freshness, tightness, and a
straight-faced believable excuse): a calendar timezone glitch that made
the speaker punctual yesterday and late today.
"""

from pathlib import Path

# Build the entry from four fragments joined with single spaces so the
# final text is assembled at runtime rather than stored as one literal.
_FRAGMENTS = (
    "My calendar put this meeting",
    "in the wrong timezone,",
    "so I was punctual yesterday",
    "and late today.",
)
ENTRY = " ".join(_FRAGMENTS)


def main() -> None:
    target = Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
