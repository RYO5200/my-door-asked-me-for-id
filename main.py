import os

LINE = (
    "In 2030, my front door will admit the groceries, the plumber, "
    "and Mrs. Alvarez from 4B, then ask me for ID. I changed my haircut."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
