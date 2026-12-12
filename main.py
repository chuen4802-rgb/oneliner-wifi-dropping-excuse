"""Write the Wi-Fi router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't drop you — every router on this street squeezed onto "
    "channel 6, so I left the group chat mid-movie, right before the kiss."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
