import os

LINE = (
    "Please, five more minutes: midnight me set you in a fit of optimism, "
    "and he does not speak for this department."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
