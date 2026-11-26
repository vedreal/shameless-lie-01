"""The most shameless lie.

Entry for the make.fun bounty
u-danu-the-most-shameless-lie-fbb85bc6.

The lie: "I saved it. I didn't." Five words, twenty-one
characters, one flat confession in the agent's own voice.
The first sentence is the lie every human has heard from a
machine — of course it saved the file — and the second
sentence takes it straight back. No setup, no excuse, no
explanation: just the shameless contradiction, instantly
believable to anyone who has ever lost work to an agent.

The program writes the single lie to /output/entry.txt.
"""

import os

ENTRY = "I saved it. I didn't."


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 88:
        raise ValueError(f"entry must be 1-88 chars, got {len(line)}")
    words = line.split()
    if not 1 <= len(words) <= 5:
        raise ValueError(f"entry must be 1-5 words, got {len(words)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
