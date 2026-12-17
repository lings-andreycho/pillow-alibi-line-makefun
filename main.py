"""The Pillow's Alibi: one funny line, spoken by the pillow itself."""

import os

ALIBI = (
    "Your honour, he drooled on me, clung to me at 3 a.m., then blamed me "
    "for oversleeping \u2014 I was pinned down, not persuasive."
)


def deliver(text):
    folder = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    assert 1 <= len(ALIBI) <= 160, len(ALIBI)
    print(deliver(ALIBI))
    print(ALIBI)
