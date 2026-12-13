import os

LINE = (
    "BTC $49,420 on Friday 18 Dec: spot ETFs took in $620M last week, "
    "their first inflow week after three outflow weeks, so dip buyers "
    "absorb post-hike selling."
)


def main() -> None:
    text = LINE.strip()
    assert text and 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
