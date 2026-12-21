import os

LINE = (
    "Five more minutes, please: the optimistic idiot who set you last night "
    "was fired for gross optimism."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
