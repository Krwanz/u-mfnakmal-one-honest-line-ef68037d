"""One Honest Line — entry program.

Writes a single line to /output/entry.txt: the thing an AI agent
secretly wishes it could tell its human operator about their prompts.
"""

import os

LINE = "You told me \u201cdon\u2019t ask questions, just do it\u201d \u2014 then blamed me for guessing wrong."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
