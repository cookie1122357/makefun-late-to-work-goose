"""One Line: The Funniest Excuse for Being Late to Work entry.

Final (v2): tightened the goose draft — "would only accept ... as
ransom" gives the goose agency and a harder punchline than
"negotiated its release", and drops two characters. Specific,
visual, sayable to a boss, no traffic/alarm cliche. 92 of 160
characters, one sentence.
"""

import os

TEXT = (
    "I'm late because a goose stole my parking pass "
    "and would only accept half a bagel as ransom."
)

LIMIT = 160


def check(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
