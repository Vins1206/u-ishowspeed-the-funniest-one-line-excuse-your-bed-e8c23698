"""Write the bed's one-line excuse to the judged output file."""

import os

LINE = (
    "I told your pillow to tell the alarm you'd died, the blanket "
    "signed as witness, and I'm keeping your left sock until Monday "
    "stops knocking."
)


def main() -> None:
    # Gate guard: one English line, 1-280 characters, no newline.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
