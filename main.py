"""Entry for make.fun's "The One-Sentence Office Joke-Off".

Writes one original office-life joke, a single sentence, to
/output/entry.txt.
"""

import os

LINE = (
    "The office plant has outlived three managers, two restructurings "
    "and one office move — so technically, we all report to the plant now."
)

MAX_CHARS = 199  # the contest's cap for /output/entry.txt


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"entry is {len(LINE)} chars, over the {MAX_CHARS} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
