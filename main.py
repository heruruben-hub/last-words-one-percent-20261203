"""Last Words at One Percent: write the battery's final line."""

import os

LINE = (
    "Oh, NOW you lower the brightness? "
    "Sweet of you, but the funeral's already booked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
