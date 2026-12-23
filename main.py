import os

LINE = (
    "Resolution: stop apologizing for everything. Sorry\u2014by 9:04 a.m. I'd "
    "apologized to a chair, then to the stranger who watched me apologize to the chair."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
