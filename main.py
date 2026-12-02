#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt.
Pure stdlib, deterministic, no network, no secrets.
"""
import os

# Final version: three-paragraph escalation meets the missing-letters twist.
# Paragraph one breaks the heart, paragraph two breaks the brain, and
# paragraph three sends the 'o' and 'ay' of "okay" to therapy, so the
# lone 'k' reads as the sole survivor — specific, vivid, punchline last.
_EXCUSE = (
    "Paragraph one broke my heart, paragraph two broke my brain, "
    "and paragraph three left the 'o' and 'ay' of my 'okay' in therapy "
    "— 'k' was all that survived."
)


def build_excuse():
    """Return the final one-line excuse, exactly 154 characters."""
    return _EXCUSE


def main():
    excuse = build_excuse()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(excuse)


if __name__ == "__main__":
    main()
