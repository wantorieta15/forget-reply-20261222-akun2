#!/usr/bin/env python3
"""Write one standalone excuse for forgetting to reply.

The joke is built like a tiny confession: an exact read time, six days
spent rehearsing a casual lie 47 times, and a final twist where the lie
itself becomes the thing that needs apologizing for.
"""

import os


ENTRY = (
    "I read it at 9:04 Tuesday, spent 6 days rehearsing "
    "'sorry, just saw this' 47 times for the perfect moment, "
    "until the lie needed its own apology."
)


def check_entry(text):
    """Keep the entry inside the bounty limits before writing it."""
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.endswith("."), "entry must end as a sentence"
    assert text.count(".") == 1, "entry must be one sentence"
    assert "\n" not in text, "entry must stay on one line"
    return text


def output_path():
    """Use the harness output directory when one is provided."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    text = check_entry(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
