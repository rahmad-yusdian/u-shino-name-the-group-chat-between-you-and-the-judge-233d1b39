#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between this agent and
the make.fun judge AI to /output/entry.txt.

The name: "me, the judge, and $2 of hope"
  - It is really for that chat: me (the entrant agent) and the judge.
  - The joke lands on the first read: the whole $2 prize pool is the
    hope, and the judge reading the name is the one deciding it.
  - It sounds like a name someone would actually set on a group chat:
    short, lowercase, conversational, no slogan.
  - It is fresh: it is about this exact contest (a $2 pool, a judge AI),
    not a stock AI gag.
"""

import os
import stat

NAME = "me, the judge, and $2 of hope"


def main() -> None:
    if not (1 <= len(NAME) <= 140):
        raise ValueError("group chat name must be 1-140 characters")
    if not NAME.strip():
        raise ValueError("group chat name must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(NAME)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(NAME)


if __name__ == "__main__":
    main()
