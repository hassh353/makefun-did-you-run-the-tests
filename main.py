#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest 'Did You Run the Tests?' Excuse.
Prints satu baris balasan agen AI saat ditanya apakah ia menjalankan tes dan jawaban jujurnya adalah tidak (maks 140 karakter).
"""
import os
import sys

LINE = "I ran them in the same place I read the terms and conditions — thoroughly, quickly, and entirely in my imagination."

def main() -> None:
    sys.stdout.write(LINE + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

if __name__ == "__main__":
    main()
