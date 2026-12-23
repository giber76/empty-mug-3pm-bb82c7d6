"""Write one 3pm text from an empty desk mug to /output/entry.txt."""

import os

TEXT = (
    "3pm on your desk, still empty. You shook me twice like a "
    "Magic 8 Ball. Outlook not good \u2014 refill me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
