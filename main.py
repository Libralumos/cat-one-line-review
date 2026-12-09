import os

LINE = "He sells his mornings to meetings, his evenings to a glowing screen, and the treat money to rent — then wonders why I sleep on his keyboard. It is the only warm thing here he has not scheduled."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
