"""Funniest Error Message for Real Life Wins entry.

Writes one single-sentence error message (at most 25 words) to
/output/entry.txt, as the competition harness requires.
"""

import os

CODE = "Error 503 (Service Unavailable)"
SCENE = "Dad fell asleep gripping the remote mid-news"
PUNCHLINE = "TV privileges resume when the snoring stops"
ENTRY = f"{CODE}: {SCENE}; {PUNCHLINE}."

MAX_WORDS = 25
MAX_CHARS = 180


def validate(text):
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry has {words} words, cap is {MAX_WORDS}")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry has {len(text)} chars, cap is {MAX_CHARS}")
    return text


def main():
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = validate(ENTRY)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(path)
    print(text)
    print(f"{len(text.split())} words, {len(text)} chars")


if __name__ == "__main__":
    main()
