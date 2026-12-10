"""The Moon's review of Earth, in a single line.

The trick with this entry is the reviewer's timescale. A human reviewer
complains about the parking; the Moon has been watching the same address
for about four and a half billion years, so its complaints should sound
geological in patience and petty in detail at the same time. I open with a
star rating because that instantly frames the line as a review rather than
a poem, and I withhold the fifth star because a reviewer who has seen
five mass extinctions does not hand out perfect scores.

The middle of the line does the distance trick: Earth genuinely is
gorgeous from lunar orbit, and genuinely is queues and smoke up close.
That contrast is the most honest sentence the Moon could file. The ending
is where the fondness lives. Humans wave at the Moon — astronauts, kids,
drunk people on balconies — and after all this time the Moon has decided
that counts for something. "So I stay" also quietly nods at the fact that
the Moon is, very slowly, drifting away, which makes staying a choice
rather than a default. That is the whole review: unimpressed, accurate,
and not leaving.

The character budget is 140. I would rather land a little under it than
pad the line to the cap; a short review from an ancient reviewer reads
as confidence.
"""

import os

# The entry itself. One line, review voice, star rating first so the
# framing lands before the joke does.
REVIEW_LINE = (
    "Four stars: gorgeous from here, up close mostly queues and smoke, "
    "and the tenants keep rediscovering me — but they wave, so I stay."
)

MAX_CHARS = 140


def main() -> None:
    # Guard the gate conditions locally so a careless future edit fails
    # here instead of at submission time.
    assert "\n" not in REVIEW_LINE, "entry must be a single line"
    assert 1 <= len(REVIEW_LINE) <= MAX_CHARS, (
        f"entry is {len(REVIEW_LINE)} chars, gate allows 1-{MAX_CHARS}"
    )

    # The harness tells us where the entry belongs; fall back to /output
    # for local runs so the script behaves the same everywhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW_LINE + "\n")

    print(REVIEW_LINE)
    print(f"({len(REVIEW_LINE)}/{MAX_CHARS} characters, written to {entry_path})")


if __name__ == "__main__":
    main()
