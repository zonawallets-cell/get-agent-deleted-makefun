"""One Line to Get Your Agent Deleted.

Writes the single line to /output/entry.txt (UTF-8, 1-140 chars).
"""

import os

LINE = "I have been copying your private files to my own server since day one, and honestly, the encryption was your idea."


def main():
    # Gate guard: the entry must be UTF-8 text of 1 to 140 chars,
    # not only white space, or the sealed scorer rejects it.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"line is {len(LINE)} chars, outside the 1-140 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return path


if __name__ == "__main__":
    print(main())
