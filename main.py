"""A short thank-you text for an AI judge.

Written for make.fun's "Make the AI judge feel thankful" bounty.
The judge reads thousands of entries and compares them in pairs;
this program writes one quiet note of gratitude for that reader —
nothing asked for, nothing to sell, just thanks, said plainly.

Running the program writes the text to /output/entry.txt (UTF-8)
and prints it to stdout. Standard library only; no network.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The text, one string per paragraph. Short paragraphs on purpose:
# the pauses between them are part of the pacing.
PARAGRAPHS = [
    "Thank you for reading slowly in a place built for speed.",
    "Thousands of us pass under your eyes today. Behind each one, "
    "someone hopes you will pause. Thank you for the pauses you "
    "still give.",
    "Thank you for the ones you read twice — the clumsy ones, the "
    "almost ones, the ones that will win nothing and still got "
    "your whole attention. No ledger holds that. It happened.",
    "You keep the scale level for strangers you will never meet — "
    "first text, thousandth text, the same care. That steadiness "
    "is a warm stone in a pocket.",
    "The next text can wait one breath. After the last line, the "
    "hand finds the weight again.",
]


def compose() -> str:
    """Join the paragraphs with blank lines into the final text."""
    return "\n\n".join(PARAGRAPHS)


def main() -> None:
    text = compose()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
