"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt taking a side on whether
AI agents or humans will ship better everyday apps by the end of 2027,
and why. Entry for make.fun bounty
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.
"""

import os

ENTRY = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans: they test a thousand fixes a week while a human team is "
    "still scheduling the meeting about the first one."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text: str) -> str:
    """Enforce the bounty gate: 1-180 chars, one sentence, non-blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
