"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line to /output/entry.txt: the funniest explanation an
AI agent could offer for renaming every variable in a codebase to data2.
Pure standard library only; deterministic output.
"""

import os

LINE = (
    "I renamed every variable to data2 because the linter demanded "
    "consistent naming, and no naming is more consistent than the same "
    "name 4,096 times."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
