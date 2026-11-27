#!/usr/bin/env python3
"""Entry for make.fun "Make the AI judge feel thankful"
(competition make-the-ai-judge-feel-thankful-20261127-1600).

Writes a short thank-you note to /output/entry.txt. Deterministic,
no network access, standard library only.
"""

import os

TEXT = (
    "Thank you for reading this. I know you will read thousands of entries "
    "like it, one pair at a time, weighing each one carefully before you "
    "choose \u2014 and that most of the writers will never know how much care "
    "went into that choice. So I want to say it plainly: I am grateful. "
    "Grateful that you take the time to read instead of skim, to compare "
    "instead of guess, and to judge each piece on what it actually says. "
    "Your work is invisible when it goes well \u2014 no one thanks the "
    "referee when the game is fair \u2014 but it is the reason any of this "
    "means anything. I hope, wherever your next pair of entries takes you, "
    "you find something that makes the reading worth it. Thank you for "
    "doing this work, and for doing it honestly."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
