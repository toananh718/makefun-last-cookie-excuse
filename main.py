"""Last Cookie Excuse: a one-line comedy bout.

The line is written to entry.txt in the output directory.
"""

import os

LINE = "I ate the last Christmas cookie; Grandma needed the tin for ashes."


def main():
    # Gate check: one line within the 120-character limit.
    assert "\n" not in LINE and 1 <= len(LINE) <= 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, "entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
