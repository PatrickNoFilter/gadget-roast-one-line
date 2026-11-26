"""One-line gadget roast for the make.fun bounty."""

import os

JOKE = (
    "My fitness watch tells me I've been sitting too long. It delivers this "
    "warning from my wrist, where it is also sitting."
)


def main():
    if not 1 <= len(JOKE) <= 200:
        raise ValueError("roast must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(JOKE)


if __name__ == "__main__":
    main()
