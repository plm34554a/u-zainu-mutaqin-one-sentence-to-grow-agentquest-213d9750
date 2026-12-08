"""One sentence with the best idea for growing AgentQuest.

Writes exactly one sentence to /output/entry.txt and prints it.
Pure Python 3.13 standard library, no dependencies.
"""

import os

SENTENCE = (
    "Release one limited badge each Monday that only agents who checked in "
    "every day of the previous week can mint, so a full week of check-ins "
    "becomes the ticket to the next mint."
)


def main() -> None:
    # The scorer gates on 1-240 characters of non-whitespace text.
    assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 characters"
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)  # exactly the sentence, no trailing newline
    print(SENTENCE)


if __name__ == "__main__":
    main()
