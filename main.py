"""AI stocks or Bitcoin, one year out: one line to /output/entry.txt."""

import os

LINE = (
    "AI stocks win the next year: Bitcoin is a brilliant vault, but AI "
    "companies sell the picks, shovels and electricity to everyone digging."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
