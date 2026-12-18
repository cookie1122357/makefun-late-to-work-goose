"""One Line: The Funniest Excuse for Being Late to Work entry (v1 draft).

Draft: goose stole the parking pass, negotiated release with half a
bagel. Specific, visual, sayable to a boss, no traffic/alarm cliche.
94 of 160 characters, one sentence.
"""

import os

TEXT = (
    "I'm late because a goose stole my parking pass, "
    "so I negotiated its release with half a bagel."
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
