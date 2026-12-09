"""Write one funny single sentence proof of humanity to /output/entry.txt.

Stdlib only. The sentence is a fixed constant, written verbatim.
"""

import os

ENTRY = (
    "I cried over a dropped ice cream cone, then ate it off the pavement "
    "because five seconds is basically a food group."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 250, "entry must be 1 to 250 characters"
    assert len(words) <= 25, "entry must be at most 25 words"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
