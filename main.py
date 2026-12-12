"""Write the one-line honest restart popup to /output/entry.txt."""

import os

ENTRY = (
    "Restart required: yes, mid-screen-share, 40 unsaved tabs — we waited "
    "till you looked busy to move one icon and add an AI button nobody "
    "asked for. 'A few minutes' = 47. [Now] [Snooze (lie)]"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
