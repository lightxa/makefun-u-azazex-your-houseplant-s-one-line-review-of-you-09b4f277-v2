"""Your Houseplant's One-Line Review of You (variant 2).

Writes the houseplant's one-line review of its human caretaker to
/output/entry.txt. Pure stdlib, deterministic, no network access.
"""

import os

ENTRY = (
    "One star. My human drowns me daily, then whispers "
    "'grow, baby, grow' like the pep talk does the photosynthesis."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
