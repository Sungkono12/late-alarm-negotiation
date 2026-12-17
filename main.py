"""Late to Work Excuse: writes one funny line to /output/entry.txt.

No dependencies, no network, deterministic output.
"""
import os

LINE = (
    "My alarm did go off, but it negotiated a snooze with my pillow "
    "and I was not invited to the meeting."
)


def main() -> None:
    # Bounty rule: a single line of at most 120 characters.
    assert "\n" not in LINE and len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
