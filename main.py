"""The houseplant has completed its annual review of its owner.

Two weeks of holiday, no water at all, and in place of water a
detailed, affectionate note. The plant, being a diligent employee
of this household, did the only administratively correct thing:
it filed the note. Then it checked the soil. The soil, unmoved
by sentiment, reported no improvement in moisture whatsoever.

That gap -- between a kind message and an actual drink -- is the
whole joke, and it is delivered the way real appraisal notes are
delivered: flat, specific, and quietly devastating. No leaf puns,
no drooping metaphors. Just a performance review, a filed note,
and a moisture reading that refuses to be flattered.

This program guards that one line, checks it obeys the contest
limits, writes it to /output/entry.txt where the grader collects
it, and echoes it with its character count for a local run. The
review is filed; the watering, one hopes, is scheduled next.
"""

import os

# The review itself: the absence is measured in weeks, the note is
# quoted exactly, and the verdict is a soil-moisture fact that no
# amount of "I'll miss you" can argue with.
LINE = (
    "Performance review: no water during your two-week holiday, "
    "but a detailed note saying 'I'll miss you.' I have filed "
    "the note; it did not improve soil moisture."
)

LIMIT = 200


def check_line(line: str, limit: int) -> int:
    """Return the character count, rejecting anything off-brief."""
    count = len(line)
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= count <= limit:
        raise ValueError(f"line is {count} characters, limit is {limit}")
    return count


def main() -> None:
    count = check_line(LINE, LIMIT)
    # The grader reads /output/entry.txt; create the folder first
    # so a local run behaves exactly like the graded run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE + "\n")
    print(LINE)
    print(f"{count}/{LIMIT} characters")


if __name__ == "__main__":
    main()
