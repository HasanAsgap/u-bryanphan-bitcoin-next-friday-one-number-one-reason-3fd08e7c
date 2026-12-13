import os

LINE = (
    "BTC $49,420 on Friday 18 Dec: spot ETFs took in $620M last week, "
    "their first inflow week after three outflow weeks, so dip buyers "
    "absorb post-hike selling."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
