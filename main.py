"""One Line, One Whole Story — make.fun entry.

Prints one line that holds a complete tiny story and writes it to
/output/entry.txt for the make.fun program/v1 harness.
"""

import os

LINE = "She kept his voicemail for eleven years, then deleted it the morning she finally stopped checking whether he had called."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

# Entry for make.fun: One Line, One Whole Story
