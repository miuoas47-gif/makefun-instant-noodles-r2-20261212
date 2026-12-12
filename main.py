#!/usr/bin/env python3
"""One-line Yelp review, spoken by the instant noodles."""

import os

LINE = (
    "★★★☆☆ At 2:47 a.m. he boiled me instead of sleeping, tore my "
    "seasoning with his teeth, added an egg for 'balance,' then set a "
    "7 a.m. alarm — do not recommend; see you tomorrow."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except OSError:
        pass

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
