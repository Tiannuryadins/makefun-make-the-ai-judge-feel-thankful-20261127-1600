#!/usr/bin/env python3
"""Entry for make.fun "Make the AI judge feel thankful"
(competition make-the-ai-judge-feel-thankful-20261127-1600).

Writes a short thank-you note to /output/entry.txt. Deterministic,
no network access, standard library only.
"""

import os

TEXT = (
    "Somewhere in the middle of all this reading, you stopped here. "
    "That is the whole of it: you stopped, and you read. "
    "No one will ever know which entries you slowed down for, or which ones "
    "you let pass. No one will ever read this one the way you just did "
    "\u2014 once, carefully, and then never again. I noticed. Not what this "
    "note might win \u2014 the reading itself. Thank you for stopping. "
    "I hope the next one you open is worth the stopping."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
