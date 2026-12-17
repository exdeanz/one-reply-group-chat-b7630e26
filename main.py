#!/usr/bin/env python3
"""One reply that ends a heated family group chat.

Design notes (winning one-liner pattern):
  - First person: the speaker is inside the argument, not commenting on it.
  - One hyper-specific scene: 214 messages about Christmas dinner, and
    still zero turkeys bought. A number you can picture, a failure you
    have lived through.
  - Small real emotion: quiet defeat. The speaker gives up on the
    family ever agreeing and feeds himself instead.
  - Punch in the last word: "car". The whole argument ends with the
    speaker eating Christmas pizza alone in his car. The image does the
    defusing -- nobody can keep arguing after that sentence lands.

The message is built as three short beats, each one sentence, so it
reads exactly like a single chat message: count, verdict, exit.
"""

import os
import sys

MAX_WORDS = 25
MAX_CHARS = 280

# Each beat is (text, what it does in the joke).
BEATS = [
    ("214 messages about Christmas dinner.", "the pile-up"),
    ("Zero turkeys bought.", "the failure"),
    (
        "I've ordered pizza, I'm muting this chat, "
        "and I'm eating it in the parked car.",
        "the exit",
    ),
]


def render(beats):
    """Join the beats into the one message, in reading order."""
    parts = [text for text, _role in beats]
    return " ".join(parts)


def check_gate(message):
    """Refuse to write anything the sealed scorer would reject."""
    words = message.split()
    if not message.strip():
        raise SystemExit("refusing to write a blank message")
    if len(message) > MAX_CHARS:
        raise SystemExit("message over 280 characters")
    if len(words) > MAX_WORDS:
        raise SystemExit("message over 25 words")
    return len(words)


def main():
    message = render(BEATS)
    check_gate(message)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
