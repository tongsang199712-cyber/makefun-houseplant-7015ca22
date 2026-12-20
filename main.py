import os

LINE = "Day 47 without water. You just apologized to the fake cactus for bumping it. I saw everything."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
