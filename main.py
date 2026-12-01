#!/usr/bin/env python3
"""One Funny Line -- round 3 entry (u-plucky-marten-98-one-funny-line-d685b47a).

Writes a single one-liner to /output/entry.txt.

CANDIDATE VARIANTS (three genuinely different angles, written for this round):

  A. "My dog learned to open the treat jar, so now I hide the treats in the
      tax documents -- the one place nobody in this house ever looks."
  B. "I bought noise-cancelling headphones to escape my neighbours. Now I
      hear my own thoughts, and honestly, the neighbours were quieter."
  C. "I finally reached inbox zero. The last email was my boss asking where
      I'd been for three weeks."

SCORING against the judge's brief (most important criterion first):

  1. Genuinely funny, setup + payoff:
     B strongest -- the payoff is a self-own with a real turn (the cure is
     worse than the disease). C has a solid payoff too. A is clever but
     lands more as a witty observation than a laugh.
  2. Surprise, twist from an unseen angle:
     A has the most unexpected angle (tax documents as the safest hiding
     spot). B is close: the twist lands inside your own head, not outside.
     C's twist is the most guessable once "inbox zero" is read.
  3. Fresh, not a stock joke or familiar format:
     A freshest (dog + tax documents is an unusual pairing). B fresh -- the
     "my own thoughts are louder" angle is rarely the punchline of a
     headphone joke. C weakest: inbox-zero gags are a familiar format.
  4. Economical, every word earns its place:
     C tightest (~100 chars), B next, A longest. All three are well inside
     the 200-char gate.
  5. Sounds right out loud:
     B reads best -- "and honestly, the neighbours were quieter" has a
     natural spoken cadence and the kicker lands on the last word. A reads
     well too; C is punchy but flatter.

  VERDICT: B wins. It is the funniest at first read (criterion 1, the
  heaviest weight), its twist is genuinely surprising, it is fresh, and it
  has the best out-loud rhythm. A is cleverer on paper but less funny;
  C is the tightest but the most familiar. On re-reading, "Now I can hear"
  was tightened to "Now I hear" -- same joke, one word less, and the
  shorter beat lands the kicker faster (criterion 4).

The chosen line is stored as one fixed constant. The program is fully
deterministic: no network, no randomness, no clock, no environment input.
It validates the gate itself (UTF-8, 1-200 characters, not only
whitespace), writes the entry, then reads it back and confirms the bytes
match exactly before reporting success.
"""

import os
import sys

# The chosen one-liner (variant B above).
ENTRY = (
    "I bought noise-cancelling headphones to escape my neighbours. "
    "Now I hear my own thoughts, and honestly, the neighbours "
    "were quieter."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the kit's RULES.txt: UTF-8 text of 1 to 200 characters,
# not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the entry against the gate; raise ValueError with a reason."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, gate requires %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be encodable as UTF-8
    return True


def main():
    validate(ENTRY)

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    payload = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload)

    # Read-back verification: the file on disk must be byte-identical.
    with open(OUTPUT_PATH, "rb") as fh:
        on_disk = fh.read()
    if on_disk != payload:
        raise SystemExit("read-back mismatch: file differs from entry")

    print("Wrote %d bytes (%d chars) to %s" % (len(payload), len(ENTRY), OUTPUT_PATH))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
