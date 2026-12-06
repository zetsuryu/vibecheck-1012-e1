#!/usr/bin/env python3
"""Vibe Check entry: write one funny, specific line naming the vibe of my codebase."""

import os

LINE = "The vibe is a comment from 2021 saying \"fix before launch\" sitting under a feature that shipped, got paying users, and now funds the office snacks."

# Chosen from 8 candidates: builder, reviser and the TokenRouter second judge
# (DeepSeek) all ranked this line first. It bends the stock TODO-comment trope
# somewhere new — the 2021 "fix before launch" note sits under a feature that
# shipped, earned paying users, and now funds the office snacks — so the fossil
# is proof the codebase works, not proof it is broken.


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-199 characters.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate needs 1-199"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
