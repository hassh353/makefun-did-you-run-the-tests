#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest 'Did You Run the Tests?' Excuse".

Prints a single-line excuse, at most 140 characters long.
"""

LINE = "I ran them in the same place I read the terms and conditions — thoroughly, quickly, and entirely in my imagination."
# One line, one excuse — the whole entry fits in a single print.


def main():
    print(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
