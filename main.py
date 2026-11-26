#!/usr/bin/env python3
"""One Star, Five Stars for the Food — make.fun text bounty entry.

Writes a single-sentence, one-star review of Earth from an alien tourist
who still compliments the food, to /output/entry.txt with no trailing
newline. Gate: UTF-8 text, 1-200 characters, not only whitespace.

The line: an alien visitor lists three distinctly alien grievances —
screaming locals, gravity hurting its knees, Wi-Fi dying mid-abduction —
then turns on the food: the tacos were so good it almost forgave the
entire species. The turn is the joke: the compliment is genuine, and it
is the only thing standing between Earth and total condemnation.
"""

import os

ENTRY = (
    "One star: the locals screamed at my tentacles, the gravity filed a "
    "complaint with my knees, and the Wi-Fi died mid-abduction \u2014 but "
    "the tacos were so good I almost forgave the entire species."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and confirm what was written is exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry differs from the entry text"


if __name__ == "__main__":
    main()
