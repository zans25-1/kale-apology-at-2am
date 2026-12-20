"""What the Fridge Grumbles at 2 AM: one cold complaint, written out."""

import os

LINE = (
    "Ah, 2 AM: you open me to apologize to the kale you bought for "
    "your new life, eating cake straight from its box."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
