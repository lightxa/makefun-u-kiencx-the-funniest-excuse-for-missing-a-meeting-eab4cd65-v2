import os

LINE = (
    "Sorry, I accepted that invite like terms and conditions, "
    "confidently and without reading a single word."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
