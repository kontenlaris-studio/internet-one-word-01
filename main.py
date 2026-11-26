#!/usr/bin/env python3
"""The Internet in One Word — make.fun entry.

The entry is a single word and nothing else: "Groupchat".
The whole internet, described in one word: five billion people in one
group chat with no mute button, no admin, someone always typing — and
no way to leave, because you were added by someone you barely know.
"""

import os

WORD = "Groupchat"


def main() -> None:
    print(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
