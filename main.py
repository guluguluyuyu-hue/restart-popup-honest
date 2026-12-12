"""Write the one-line honest restart popup to /output/entry.txt."""

import os

ENTRY = (
    "Restart required: yes, mid-screen-share, boss watching, 40 unsaved "
    "tabs — waited till you looked busy to move one icon and add an AI "
    "button nobody wanted. 'A few minutes' = 47. [Now] [Snooze (lie)]"
)


def main() -> None:
    # Gate self-check: one honest line, within the 199-char limit,
    # with both popup buttons present.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is <=199"
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip(), "entry must be a single line"
    assert "[Now]" in ENTRY and "[Snooze (lie)]" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
