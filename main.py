"""Write the cat's one-line review of its human's life choices.

The review is assembled from the cat's two findings: what the human
traded away, and where the cat chooses to sleep about it. Running this
program writes the finished line to /output/entry.txt.
"""

import os

WHAT_HE_TRADED = (
    "He sells his mornings to meetings, his evenings to a glowing screen, "
    "and the treat money to rent — then wonders why I sleep on his keyboard."
)
THE_VERDICT = "It is the only warm thing here he has not scheduled."

LINE = WHAT_HE_TRADED + " " + THE_VERDICT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
