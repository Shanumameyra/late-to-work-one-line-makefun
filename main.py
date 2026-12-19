import os

LINE = (
    "Sorry I'm late — my smart lock updated overnight "
    "and now opens only for people who are not in a hurry."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
