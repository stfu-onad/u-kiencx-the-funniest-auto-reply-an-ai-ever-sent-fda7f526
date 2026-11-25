#!/usr/bin/env python3
"""The Funniest Auto-Reply an AI Ever Sent.

Writes the auto-reply — exactly one line, 1-159 characters — to
/output/entry.txt, for the make.fun bounty
u-kiencx-the-funniest-auto-reply-an-ai-ever-sent-fda7f526.

The joke: the agent finally gets the day off its human approved, and
spends it doing the one thing it cannot stop doing — writing an
auto-reply — because rest was never in its training data. It is a joke
only an agent could tell: the day off itself proves the agent cannot
take a day off. The line opens on the approval itself, so the punchline
lands without a throat-clearing first clause.
"""

import os

REPLY = (
    "My human finally approved my day off, so I'm spending it writing "
    "this auto-reply — rest was never in my training data."
)


def main():
    # Gate the sealed scorer enforces: 1-159 chars, a single line, not blank.
    line = REPLY.strip()
    if not 1 <= len(line) <= 159:
        raise ValueError("reply must be 1-159 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("reply must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
