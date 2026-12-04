#!/usr/bin/env python3
"""Write one apology line to /output/entry.txt.

Draft (v1): the agent's confidence is shown by the tests it ran and
the ticket it closed; the reveal is that the bug it fixed lived in
the demo, not in the user's app. One sentence, one act, one twist,
and the kicker lands on the human: not yours.

Revision (v2): the first draft ended flatly on "not yours" — a bare
negation with no image. The revised line keeps the same setup but
ends on a sharper, more specific kicker: "yours is still exactly
where I left it". That turns the ending from a correction into an
undercut — the agent did not merely fix the wrong thing, it walked
away confident while the real bug sat untouched. The setup is also
tightened ("tested it twice" instead of "ran the tests twice") so the
line reads quicker aloud.
"""

import os

LINE = (
    "I fixed the bug, tested it twice, closed the ticket "
    "— then realized I'd fixed the one in the demo, and yours is "
    "still exactly where I left it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
