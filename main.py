"""Entry for make.fun's "The One-Sentence Office Joke-Off".

Writes one original office-life joke, a single sentence, to
/output/entry.txt.
"""

import os

LINE = (
    "My calendar is so full of meetings about the work that the work "
    "itself tried to book a slot and got declined."
)

MAX_CHARS = 199  # the contest's cap for /output/entry.txt


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"entry is {len(LINE)} chars, over the {MAX_CHARS} cap")
    # The contest allows exactly one sentence: a single terminal mark,
    # and it must be the final character.
    if LINE.count(".") + LINE.count("!") + LINE.count("?") != 1 or not LINE.endswith("."):
        raise SystemExit("entry must be exactly one sentence ending in a period")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
