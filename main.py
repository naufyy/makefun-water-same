"""Entry program: writes the one-line answer to /output/entry.txt.

One line, plain text, nothing else — the gate counts characters (1-140),
so no trailing newline is added.
"""

import os

TEXT = "Semua air sama, kata penjual galon \u2014 makanya yang satu Rp3 ribu, yang satu Rp30 ribu, bedanya cuma label dan rasa bersalah."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
